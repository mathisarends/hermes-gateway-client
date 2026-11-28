"""Events, interactive requests and completion of a single prompt."""

import asyncio
from collections import deque
from collections.abc import AsyncIterator

from .domains.approval.models import ApprovalResult
from .domains.clarify.models import ClarifyResult
from .domains.message.models import MessageCompletePayload
from .errors import GatewayDisconnectedError, GatewayError
from .events import MessageComplete, TurnEvent

# The answer to a server request, resolved when the consumer responds.
Reply = asyncio.Future[ApprovalResult | ClarifyResult]


class TurnFeed:
    """The producer side of a turn: a bounded buffer and its open prompts."""

    def __init__(self, closed: asyncio.Event, queue_size: int) -> None:
        self.connection_closed = closed
        self.admission_id: str | None = None
        self.result: MessageCompletePayload | None = None
        self._items: deque[tuple[str | None, TurnEvent | Exception]] = deque()
        self._capacity = queue_size
        self._available = asyncio.Condition()
        self._active = True
        self._replies: set[Reply] = set()
        self._prompts: dict[str, str] = {}

    @property
    def active(self) -> bool:
        """Whether the turn context is still open."""
        return self._active

    @property
    def empty(self) -> bool:
        """Whether every buffered event has been consumed."""
        return not self._items

    @property
    def completed(self) -> bool:
        """Whether this turn's message.complete was consumed or is buffered."""
        return self.result is not None or any(
            isinstance(event, MessageComplete) and self.admits(admission)
            for admission, event in self._items
        )

    def admits(self, admission: str | None) -> bool:
        """Whether an event with this admission belongs to the turn."""
        return not admission or not self.admission_id or admission == self.admission_id

    async def put(
        self, event: TurnEvent | Exception, admission: str | None = None
    ) -> None:
        """Buffer an event, waiting while the consumer is behind."""
        async with self._available:
            await self._available.wait_for(
                lambda: not self._active or len(self._items) < self._capacity
            )
            if self._active:
                self._items.append((admission, event))
                self._available.notify_all()

    async def take(self) -> tuple[str | None, TurnEvent | Exception]:
        """Remove the next buffered event and its admission."""
        async with self._available:
            await self._available.wait_for(
                lambda: bool(self._items) or not self._active
            )
            if not self._items:
                message = "The turn context has closed"
                raise GatewayError(message)
            item = self._items.popleft()
            self._available.notify_all()
            return item

    def offer_prompt(self, prompt_id: str, kind: str) -> None:
        """Record a canonical prompt the consumer may answer."""
        self._prompts[prompt_id] = kind

    def claim_prompt(self, prompt_id: str) -> None:
        """Take a prompt for answering; a prompt is answered at most once."""
        if self._prompts.pop(prompt_id, None) is None:
            message = "This prompt has already been answered or withdrawn"
            raise GatewayError(message)

    def withdraw_prompt(self, prompt_id: str) -> None:
        """Forget a prompt the gateway settled itself."""
        self._prompts.pop(prompt_id, None)

    def expect_reply(self) -> Reply:
        """Create the pending answer to a server request shown to the consumer."""
        reply: Reply = asyncio.get_running_loop().create_future()
        self._replies.add(reply)
        return reply

    def forget_reply(self, reply: Reply) -> None:
        """Drop a server request that was answered or withdrawn."""
        self._replies.discard(reply)
        if not reply.done():
            reply.cancel()

    async def close(self) -> None:
        """End the turn, releasing producers and unanswered server requests."""
        async with self._available:
            self._active = False
            self._items.clear()
            self._available.notify_all()
        self._prompts.clear()
        for reply in self._replies:
            if not reply.done():
                reply.set_exception(
                    GatewayError("Turn closed before the request was answered")
                )


class Turn:
    """A session-scoped stream. Its result is available after message.complete."""

    def __init__(self, feed: TurnFeed) -> None:
        self._feed = feed
        self._iterating = False

    @property
    def result(self) -> MessageCompletePayload:
        """The validated message.complete payload that ended the turn."""
        if self._feed.result is None:
            message = "The turn has no message.complete result yet"
            raise GatewayError(message)
        return self._feed.result

    async def __aiter__(self) -> AsyncIterator[TurnEvent]:
        """Yield the turn's events until its message.complete."""
        if self._iterating:
            message = "A turn supports one consumer at a time"
            raise GatewayError(message)
        self._iterating = True
        feed = self._feed
        closed = asyncio.create_task(feed.connection_closed.wait())
        try:
            while feed.active and feed.result is None:
                event = await self._next(closed)
                if event is None:
                    continue
                if isinstance(event, MessageComplete):
                    feed.result = event.payload
                yield event
        finally:
            self._iterating = False
            closed.cancel()
            await asyncio.gather(closed, return_exceptions=True)

    async def _next(self, closed: asyncio.Task[bool]) -> TurnEvent | None:
        """Wait for the next event; None skips one that belongs to another turn."""
        feed = self._feed
        if feed.empty and feed.connection_closed.is_set():
            raise _disconnected()
        item = asyncio.create_task(feed.take())
        try:
            await asyncio.wait((item, closed), return_when=asyncio.FIRST_COMPLETED)
            if not item.done():
                raise _disconnected()
            admission, event = item.result()
        finally:
            item.cancel()
            await asyncio.gather(item, return_exceptions=True)
        if not feed.admits(admission):
            return None
        if isinstance(event, Exception):
            raise event
        return event


def _disconnected() -> GatewayDisconnectedError:
    return GatewayDisconnectedError("Connection closed before message.complete")
