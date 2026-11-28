"""Events, interactive requests and completion of a single prompt."""

from __future__ import annotations

import asyncio
from collections import deque
from collections.abc import AsyncIterator, Awaitable, Callable, Mapping
from typing import Annotated, Literal

from pydantic import BaseModel, Field, PrivateAttr

from ._generated.events import GatewayEvent, MessageComplete, ServerRequestType
from .errors import GatewayDisconnectedError, GatewayError
from .models import ApprovalRequestParams, ClarifyRequestParams, MessageCompletePayload

ApprovalChoice = Literal["once", "session", "always", "deny"]


class ApprovalRequest(BaseModel):
    type: Literal[ServerRequestType.APPROVAL] = ServerRequestType.APPROVAL
    payload: ApprovalRequestParams
    _reply: Callable[[ApprovalChoice], Awaitable[None]] = PrivateAttr()

    async def respond(self, choice: ApprovalChoice) -> None:
        await self._reply(choice)


class ClarifyRequest(BaseModel):
    type: Literal[ServerRequestType.CLARIFY] = ServerRequestType.CLARIFY
    payload: ClarifyRequestParams
    _reply: Callable[[dict[str, str | None]], Awaitable[None]] = PrivateAttr()

    async def respond(self, *, answers: Mapping[str, str | None]) -> None:
        await self._reply(dict(answers))


TurnEvent = Annotated[
    GatewayEvent | ApprovalRequest | ClarifyRequest, Field(discriminator="type")
]


class Turn:
    """A session-scoped stream. Its result is available after message.complete."""

    def __init__(self, closed: asyncio.Event, queue_size: int):
        self._closed = closed
        self._items: deque[tuple[str | None, TurnEvent | Exception]] = deque()
        self._capacity = queue_size
        self._available = asyncio.Condition()
        self._result: MessageCompletePayload | None = None
        self._active = True
        self._iterating = False
        self._admission_id: str | None = None
        self._replies: set[asyncio.Future] = set()
        self._controls: dict[str, str] = {}

    @property
    def result(self) -> MessageCompletePayload:
        if self._result is None:
            raise GatewayError("The turn has no message.complete result yet")
        return self._result

    async def _put(
        self, event: TurnEvent | Exception, admission: str | None = None
    ) -> None:
        async with self._available:
            await self._available.wait_for(
                lambda: not self._active or len(self._items) < self._capacity
            )
            if self._active:
                self._items.append((admission, event))
                self._available.notify_all()

    async def _next(self) -> tuple[str | None, TurnEvent | Exception]:
        async with self._available:
            await self._available.wait_for(
                lambda: bool(self._items) or not self._active
            )
            if not self._items:
                raise GatewayError("The turn context has closed")
            item = self._items.popleft()
            self._available.notify_all()
            return item

    async def _close(self) -> None:
        async with self._available:
            self._active = False
            self._items.clear()
            self._available.notify_all()
        self._controls.clear()
        for reply in self._replies:
            if not reply.done():
                reply.set_exception(
                    GatewayError("Turn closed before the request was answered")
                )

    async def __aiter__(self) -> AsyncIterator[TurnEvent]:
        if self._iterating:
            raise GatewayError("A turn supports one consumer at a time")
        self._iterating = True
        closed = asyncio.create_task(self._closed.wait())
        try:
            while self._active and self._result is None:
                if not self._items and self._closed.is_set():
                    raise GatewayDisconnectedError(
                        "Connection closed before message.complete"
                    )
                item = asyncio.create_task(self._next())
                try:
                    await asyncio.wait(
                        (item, closed), return_when=asyncio.FIRST_COMPLETED
                    )
                    if not item.done():
                        raise GatewayDisconnectedError(
                            "Connection closed before message.complete"
                        )
                    admission, event = item.result()
                finally:
                    item.cancel()
                    await asyncio.gather(item, return_exceptions=True)
                if admission and self._admission_id and admission != self._admission_id:
                    continue
                if isinstance(event, Exception):
                    raise event
                if isinstance(event, MessageComplete):
                    self._result = event.payload
                yield event
        finally:
            self._iterating = False
            closed.cancel()
            await asyncio.gather(closed, return_exceptions=True)
