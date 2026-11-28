"""Conversation sessions over the generated gateway methods."""

from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from uuid import uuid4

from pydantic import MISSING

from .domains.models import AdmissionStatus
from .domains.prompt.models import CanonicalSubmitResult, PromptSubmitResult
from .errors import GatewayError, GatewayNotSentError, GatewayRPCError
from .facade import GatewayFacade
from .routing import TurnRouter
from .rpc import Dialect
from .turns import Turn


class PromptNotStartedError(GatewayError):
    """The gateway accepted the submission without starting a turn of its own."""


class Session:
    """One conversation, which runs a single prompt at a time."""

    def __init__(
        self,
        session_id: str,
        gateway: GatewayFacade,
        router: TurnRouter,
        dialect: Dialect,
    ) -> None:
        self.session_id = session_id
        self._gateway = gateway
        self._router = router
        self._canonical = dialect is Dialect.CANONICAL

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
        if self._canonical:
            return await self._submit_canonical(text)
        result = await self._gateway.prompt.submit(
            session_id=self.session_id, text=text
        )
        if not isinstance(result, PromptSubmitResult):
            message = "Expected a legacy submission receipt"
            raise GatewayError(message)
        if result.voice_stopped or result.status in ("steered", "redirected"):
            message = "The gateway did not start a separate prompt turn"
            raise PromptNotStartedError(message)
        return result.admission_id

    async def _submit_canonical(self, text: str) -> str | None:
        submission = await self._gateway.prompt.submit(
            session_id=self.session_id, text=text, input_id=uuid4().hex
        )
        if not isinstance(submission, CanonicalSubmitResult):
            message = "Expected a canonical submission receipt"
            raise GatewayError(message)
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

    def __init__(
        self, gateway: GatewayFacade, router: TurnRouter, dialect: Dialect
    ) -> None:
        self._gateway = gateway
        self._router = router
        self._dialect = dialect

    async def create(self, *, cwd: str | None = None) -> Session:
        """Create a session, optionally rooted in an absolute working directory."""
        # The gateway refuses a null directory; without one it uses its own.
        folder = MISSING if cwd is None else cwd
        explicit = MISSING if cwd is None else True
        if self._dialect is Dialect.CANONICAL:
            created = await self._gateway.session.create(
                request_id=uuid4().hex, source="cli", cwd=folder, cwd_explicit=explicit
            )
        else:
            created = await self._gateway.session.create(
                cwd=folder, cwd_explicit=explicit
            )
        return Session(created.session_id, self._gateway, self._router, self._dialect)
