"""Conversation sessions over the generated gateway methods."""

from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Literal
from uuid import uuid4

from .api import GatewayFacade
from .channel import Frame, UnhandledRequest
from .errors import (
    GatewayDisconnectedError,
    GatewayError,
    GatewayNotSentError,
    GatewayRPCError,
)
from .events import (
    ApprovalRequest,
    ClarifyRequest,
    GatewayEvent,
    MessageComplete,
    TurnEvent,
)
from .events.requests import ApprovalChoice
from .models import (
    AdmissionStatus,
    ApprovalRequestParams,
    ApprovalResult,
    CanonicalApprovalParams,
    CanonicalCreateParams,
    CanonicalPendingPrompt,
    CanonicalSubmitParams,
    ClarifyQuestion,
    ClarifyRequestParams,
    ClarifyRespondParams,
    ClarifyResult,
    PromptSubmitParams,
    SessionCreateParams,
)
from .turns import Turn


class Sessions:
    def __init__(
        self,
        api: GatewayFacade,
        dialect: Literal["legacy", "canonical"],
        closed: asyncio.Event,
        queue_size: int,
    ):
        self._api = api
        self._canonical = dialect == "canonical"
        self._closed = closed
        self._queue_size = queue_size
        self._active: dict[str, Turn] = {}
        self._draining: dict[str, str | None] = {}

    async def create(self, *, cwd: str | None = None) -> Session:
        if self._canonical:
            snapshot = await self._api.session.create(
                CanonicalCreateParams(
                    request_id=uuid4().hex,
                    source="cli",
                    cwd=cwd,
                    cwd_explicit=cwd is not None,
                )
            )
            return Session(snapshot.session_id, self)
        created = await self._api.session.create(
            SessionCreateParams(cwd=cwd, cwd_explicit=cwd is not None)
        )
        return Session(created.session_id, self)

    async def _event(
        self, envelope: Frame, payload: GatewayEvent | Exception | None
    ) -> None:
        session_id = envelope.get("session_id", "")
        if isinstance(payload, MessageComplete) and session_id in self._draining:
            expected = self._draining[session_id]
            if (
                not expected
                or not payload.admission_id
                or payload.admission_id == expected
            ):
                del self._draining[session_id]
        turn = self._active.get(session_id) if isinstance(session_id, str) else None
        if turn is None:
            return
        name = envelope["type"]
        admission = envelope.get("admission_id")
        event: TurnEvent | Exception
        if isinstance(payload, Exception):
            event = payload
        elif name in ("session.replay_gap", "session.reclaimed"):
            event = GatewayError(f"Turn stream ended with {name}")
        elif self._canonical and name in ("approval.request", "clarify.request"):
            prompt = CanonicalPendingPrompt.model_validate(
                envelope.get("payload"), extra="allow", strict=True
            )
            event = self._control(turn, envelope["session_id"], prompt)
        elif self._canonical and name in ("approval.settled", "clarify.settled"):
            details = envelope.get("payload")
            if isinstance(details, dict) and isinstance(
                key := details.get("prompt_id"), str
            ):
                turn._controls.pop(key, None)
            return
        elif payload is not None:
            event = payload
        else:
            return
        await turn._put(event, admission)

    def _control(
        self, turn: Turn, session_id: str, prompt: CanonicalPendingPrompt
    ) -> ApprovalRequest | ClarifyRequest:
        key = prompt.prompt_id
        turn._controls[key] = prompt.kind

        def claim() -> None:
            if turn._controls.pop(key, None) is None:
                raise GatewayError("This prompt has already been answered or withdrawn")

        if prompt.kind == "approval":

            async def approve(choice: ApprovalChoice) -> None:
                if choice not in prompt.choices:
                    raise ValueError("Choice was not offered by this prompt")
                claim()
                await self._api.approval.respond(
                    CanonicalApprovalParams(
                        session_id=session_id,
                        prompt_id=key,
                        execution_generation=prompt.execution_generation,
                        choice=choice,
                    )
                )

            payload = ApprovalRequestParams.model_validate(
                {
                    "session_id": session_id,
                    "request_id": key,
                    "command": prompt.command or "",
                    "description": prompt.description or "",
                    "choices": prompt.choices,
                }
            )
            approval = ApprovalRequest(payload=payload)
            approval._reply = approve
            return approval

        async def clarify(answers: dict[str, str | None]) -> None:
            if answers.keys() != {key}:
                raise ValueError("Answer the question using its qid")
            claim()
            await self._api.clarify.respond(
                ClarifyRespondParams(
                    session_id=session_id,
                    prompt_id=key,
                    execution_generation=prompt.execution_generation,
                    answer=answers[key] or "",
                )
            )

        question = ClarifyQuestion(
            qid=key,
            question=prompt.question or "",
            choices=prompt.choices,
            multi_select=bool(prompt.multi_select),
        )
        request = ClarifyRequest(
            payload=ClarifyRequestParams(session_id=session_id, questions=[question])
        )
        request._reply = clarify
        return request

    async def _request(
        self, params: ApprovalRequestParams | ClarifyRequestParams
    ) -> ApprovalResult | ClarifyResult:
        turn = self._active.get(params.session_id)
        if turn is None:
            raise UnhandledRequest(
                "approval" if isinstance(params, ApprovalRequestParams) else "clarify"
            )
        future: asyncio.Future[ApprovalResult | ClarifyResult] = (
            asyncio.get_running_loop().create_future()
        )
        turn._replies.add(future)

        worker = asyncio.current_task()

        async def respond(result: ApprovalResult | ClarifyResult) -> None:
            if future.done() or not turn._active:
                raise GatewayError(
                    "This request has already been answered or withdrawn"
                )
            future.set_result(result)
            if worker is not None:
                try:
                    await asyncio.shield(worker)
                except asyncio.CancelledError:
                    if worker.cancelled():
                        raise GatewayDisconnectedError(
                            "Request withdrawn or connection closed before the reply was sent"
                        ) from None
                    raise

        event: ApprovalRequest | ClarifyRequest
        if isinstance(params, ApprovalRequestParams):

            async def approve(choice: ApprovalChoice) -> None:
                await respond(ApprovalResult(choice=choice))

            event = ApprovalRequest(payload=params)
            event._reply = approve
        else:

            async def clarify(answers: dict[str, str | None]) -> None:
                await respond(ClarifyResult(answers=answers, outcome="submitted"))

            event = ClarifyRequest(payload=params)
            event._reply = clarify
        try:
            await turn._put(event)
            return await future
        finally:
            turn._replies.discard(future)
            if not future.done():
                future.cancel()


class Session:
    def __init__(self, session_id: str, sessions: Sessions):
        self.session_id = session_id
        self._sessions = sessions

    @asynccontextmanager
    async def prompt(self, text: str) -> AsyncIterator[Turn]:
        sessions = self._sessions
        if self.session_id in sessions._active:
            raise GatewayError("Another prompt is active on this session")
        if self.session_id in sessions._draining:
            raise GatewayError("The previous prompt is still awaiting completion.")
        turn = Turn(sessions._closed, sessions._queue_size)
        sessions._active[self.session_id] = turn
        try:
            # Subscribe first: the gateway may stream before acknowledging submission.
            in_flight = True
            try:
                if sessions._canonical:
                    receipt = (
                        await sessions._api.prompt.submit(
                            CanonicalSubmitParams(
                                session_id=self.session_id,
                                text=text,
                                input_id=uuid4().hex,
                            )
                        )
                    ).root
                    if (
                        not isinstance(receipt, AdmissionStatus)
                        or receipt.status == "terminal"
                    ):
                        in_flight = False
                        raise GatewayError("The prompt has no live execution")
                    if receipt.status == "unknown":
                        raise GatewayError(
                            "The gateway did not return a live prompt admission"
                        )
                    if receipt.ref.session_id != self.session_id:
                        raise GatewayError(
                            "The gateway admitted the prompt to a different session"
                        )
                    turn._admission_id = receipt.admission_id
                else:
                    result = await sessions._api.prompt.submit(
                        PromptSubmitParams(session_id=self.session_id, text=text)
                    )
                    if result.voice_stopped or result.status in (
                        "steered",
                        "redirected",
                    ):
                        in_flight = False
                        raise GatewayError(
                            "The gateway did not start a separate prompt turn"
                        )
                    turn._admission_id = result.admission_id
            except (GatewayNotSentError, GatewayRPCError):
                in_flight = False
                raise
            yield turn
        finally:
            completed = turn._result is not None or any(
                isinstance(event, MessageComplete)
                and (
                    not admission
                    or not turn._admission_id
                    or admission == turn._admission_id
                )
                for admission, event in turn._items
            )
            if in_flight and not completed:
                sessions._draining[self.session_id] = turn._admission_id
            del sessions._active[self.session_id]
            await turn._close()
