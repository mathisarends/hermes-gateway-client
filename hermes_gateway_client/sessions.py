"""Conversation sessions over the generated gateway methods."""

from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from uuid import uuid4

from pydantic import MISSING

from .domains.models import AdmissionStatus
from .errors import GatewayError, GatewayNotSentError, GatewayRPCError
from .facade import GatewayFacade
from .routing import TurnRouter
from .turns import Turn


class PromptNotStartedError(GatewayError):
    """The gateway accepted the submission without starting a turn of its own."""


class Session:
    """One conversation, which runs a single prompt at a time."""

    def __init__(
        self, session_id: str, gateway: GatewayFacade, router: TurnRouter
    ) -> None:
        self.session_id = session_id
        self._gateway = gateway
        self._router = router

    @asynccontextmanager
    async def prompt(self, text: str) -> AsyncGenerator[Turn, None]:
        """Submit a prompt and stream its turn until message.complete."""
        # Subscribe first: the gateway may stream before acknowledging submission.
        feed = self._router.open(self.session_id)
        in_flight = True
        try:
            try:
                feed.admission_id = await self._submit(text)
            except (GatewayNotSentError, GatewayRPCError, PromptNotStartedError):
                in_flight = False
                raise
            yield Turn(feed)
        finally:
            await self._router.close(self.session_id, in_flight=in_flight)

    async def _submit(self, text: str) -> str | None:
        """Submit the prompt and return the admission its events will carry."""
        submission = await self._gateway.prompt.submit(
            session_id=self.session_id, text=text, input_id=uuid4().hex
        )
        receipt = submission.root
        if not isinstance(receipt, AdmissionStatus) or receipt.status == "terminal":
            message = "The prompt has no live execution"
            raise PromptNotStartedError(message)
        if receipt.status == "unknown":
            message = "The gateway did not return a live prompt admission"
            raise GatewayError(message)
        if receipt.ref.session_id != self.session_id:
            message = "The gateway admitted the prompt to a different session"
            raise GatewayError(message)
        return receipt.admission_id


class Sessions:
    """Creates the conversations of one gateway connection."""

    def __init__(self, gateway: GatewayFacade, router: TurnRouter) -> None:
        self._gateway = gateway
        self._router = router

    async def create(self, *, cwd: str | None = None) -> Session:
        """Create a session, optionally rooted in an absolute working directory."""
        # The gateway refuses a null directory; without one it uses its own.
        folder = MISSING if cwd is None else cwd
        explicit = MISSING if cwd is None else True
        created = await self._gateway.session.create(
            request_id=uuid4().hex, source="cli", cwd=folder, cwd_explicit=explicit
        )
        return Session(created.session_id, self._gateway, self._router)
