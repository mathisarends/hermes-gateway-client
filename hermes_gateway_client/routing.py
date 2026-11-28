"""Route session events and server requests to the turn that awaits them."""

import asyncio

from .channel import Frame, UnhandledRequestError
from .domains.approval.models import ApprovalRequestParams, ApprovalResult
from .domains.clarify.models import ClarifyQuestion, ClarifyRequestParams, ClarifyResult
from .domains.session.models import CanonicalPendingPrompt
from .errors import GatewayDisconnectedError, GatewayError
from .events import (
    ApprovalRequest,
    ClarifyRequest,
    GatewayEvent,
    MessageComplete,
    ServerRequestType,
    TurnEvent,
)
from .events.requests import Answers, ApprovalChoice
from .facade import GatewayFacade
from .rpc import Dialect
from .turns import Reply, TurnFeed

_STREAM_ENDED = frozenset({"session.replay_gap", "session.reclaimed"})
_PROMPT_OFFERED = frozenset({"approval.request", "clarify.request"})
_PROMPT_SETTLED = frozenset({"approval.settled", "clarify.settled"})


class TurnRouter:
    """Owns the open turns of a connection and feeds them their events."""

    def __init__(
        self,
        gateway: GatewayFacade,
        dialect: Dialect,
        closed: asyncio.Event,
        queue_size: int,
    ) -> None:
        self._gateway = gateway
        self._canonical = dialect is Dialect.CANONICAL
        self._closed = closed
        self._queue_size = queue_size
        self._active: dict[str, TurnFeed] = {}
        # Sessions whose abandoned turn has not completed, by expected admission.
        self._draining: dict[str, str | None] = {}

    def open(self, session_id: str) -> TurnFeed:
        """Start receiving for a session, which runs one prompt at a time."""
        if session_id in self._active:
            message = "Another prompt is active on this session"
            raise GatewayError(message)
        if session_id in self._draining:
            message = "The previous prompt is still awaiting completion."
            raise GatewayError(message)
        feed = TurnFeed(self._closed, self._queue_size)
        self._active[session_id] = feed
        return feed

    async def close(self, session_id: str, *, in_flight: bool) -> None:
        """Stop receiving; a prompt left running blocks the session until it ends."""
        feed = self._active.pop(session_id)
        if in_flight and not feed.completed:
            self._draining[session_id] = feed.admission_id
        await feed.close()

    def has_turn(self, session_id: str) -> bool:
        """Whether a turn is currently consuming this session's requests."""
        return session_id in self._active

    async def dispatch(
        self, envelope: Frame, payload: GatewayEvent | Exception | None
    ) -> None:
        """Deliver an event envelope, or the failure to validate it, to its turn."""
        session_id = envelope.get("session_id", "")
        if isinstance(payload, MessageComplete):
            self._finish_draining(session_id, payload)
        feed = self._active.get(session_id) if isinstance(session_id, str) else None
        if feed is None:
            return
        event = self._turn_event(feed, envelope, payload)
        if event is not None:
            await feed.put(event, envelope.get("admission_id"))

    async def serve(
        self, params: ApprovalRequestParams | ClarifyRequestParams
    ) -> ApprovalResult | ClarifyResult:
        """Show a server request to the session's turn and await its answer."""
        feed = self._active.get(params.session_id)
        if feed is None:
            method = (
                ServerRequestType.APPROVAL
                if isinstance(params, ApprovalRequestParams)
                else ServerRequestType.CLARIFY
            )
            raise UnhandledRequestError(method)
        reply = feed.expect_reply()
        try:
            await feed.put(_answerable(params, feed, reply))
            return await reply
        finally:
            feed.forget_reply(reply)

    def _finish_draining(self, session_id: str, completion: MessageComplete) -> None:
        if session_id not in self._draining:
            return
        expected = self._draining[session_id]
        admission = completion.admission_id
        if not expected or not admission or admission == expected:
            del self._draining[session_id]

    def _turn_event(
        self, feed: TurnFeed, envelope: Frame, payload: GatewayEvent | Exception | None
    ) -> TurnEvent | Exception | None:
        name = envelope["type"]
        if isinstance(payload, Exception):
            return payload
        if name in _STREAM_ENDED:
            return GatewayError(f"Turn stream ended with {name}")
        if self._canonical and name in _PROMPT_OFFERED:
            prompt = CanonicalPendingPrompt.model_validate(
                envelope.get("payload"), extra="allow", strict=True
            )
            return self._prompt_request(feed, envelope["session_id"], prompt)
        if self._canonical and name in _PROMPT_SETTLED:
            details = envelope.get("payload")
            if isinstance(details, dict) and isinstance(
                key := details.get("prompt_id"), str
            ):
                feed.withdraw_prompt(key)
            return None
        return payload

    def _prompt_request(
        self, feed: TurnFeed, session_id: str, prompt: CanonicalPendingPrompt
    ) -> ApprovalRequest | ClarifyRequest:
        """Turn a canonical prompt into a request answered through an RPC."""
        key = prompt.prompt_id
        feed.offer_prompt(key, prompt.kind)
        if prompt.kind == "approval":

            async def approve(choice: ApprovalChoice) -> None:
                if choice not in prompt.choices:
                    message = "Choice was not offered by this prompt"
                    raise ValueError(message)
                feed.claim_prompt(key)
                await self._gateway.approval.respond(
                    session_id=session_id,
                    prompt_id=key,
                    execution_generation=prompt.execution_generation,
                    choice=choice,
                )

            approval = ApprovalRequestParams.model_validate(
                {
                    "session_id": session_id,
                    "request_id": key,
                    "command": prompt.command or "",
                    "description": prompt.description or "",
                    "choices": prompt.choices,
                }
            )
            return ApprovalRequest(payload=approval, reply=approve)

        async def clarify(answers: Answers) -> None:
            if answers.keys() != {key}:
                message = "Answer the question using its qid"
                raise ValueError(message)
            feed.claim_prompt(key)
            await self._gateway.clarify.respond(
                session_id=session_id,
                prompt_id=key,
                execution_generation=prompt.execution_generation,
                answer=answers[key] or "",
            )

        question = ClarifyQuestion(
            qid=key,
            question=prompt.question or "",
            choices=prompt.choices,
            multi_select=bool(prompt.multi_select),
        )
        questions = ClarifyRequestParams(session_id=session_id, questions=[question])
        return ClarifyRequest(payload=questions, reply=clarify)


def _answerable(
    params: ApprovalRequestParams | ClarifyRequestParams, feed: TurnFeed, reply: Reply
) -> ApprovalRequest | ClarifyRequest:
    """Wrap a server request so that responding resolves its pending reply."""
    # The task serving the request sends the reply once the future resolves.
    server = asyncio.current_task()

    async def deliver(result: ApprovalResult | ClarifyResult) -> None:
        if reply.done() or not feed.active:
            message = "This request has already been answered or withdrawn"
            raise GatewayError(message)
        reply.set_result(result)
        if server is None:
            return
        try:
            await asyncio.shield(server)
        except asyncio.CancelledError:
            if server.cancelled():
                message = (
                    "Request withdrawn or connection closed before the reply was sent"
                )
                raise GatewayDisconnectedError(message) from None
            raise

    if isinstance(params, ApprovalRequestParams):

        async def approve(choice: ApprovalChoice) -> None:
            await deliver(ApprovalResult(choice=choice))

        return ApprovalRequest(payload=params, reply=approve)

    async def clarify(answers: Answers) -> None:
        await deliver(ClarifyResult(answers=answers, outcome="submitted"))

    return ClarifyRequest(payload=params, reply=clarify)
