"""Interactive server requests yielded by a conversation turn."""

from collections.abc import Awaitable, Callable, Mapping
from typing import Annotated, Literal

from pydantic import BaseModel, Field, PrivateAttr

from hermes_gateway_client.domains.approval.models import ApprovalRequestParams
from hermes_gateway_client.domains.clarify.models import ClarifyRequestParams

from .notifications import GatewayEvent, ServerRequestType

ApprovalChoice = Literal["once", "session", "always", "deny"]
Answers = dict[str, str | None]


class ApprovalRequest(BaseModel):
    """A command the agent may only run after the user decides."""

    type: Literal[ServerRequestType.APPROVAL] = ServerRequestType.APPROVAL
    payload: ApprovalRequestParams
    _reply: Callable[[ApprovalChoice], Awaitable[None]] = PrivateAttr()

    def __init__(
        self,
        *,
        payload: ApprovalRequestParams,
        reply: Callable[[ApprovalChoice], Awaitable[None]],
    ) -> None:
        super().__init__(payload=payload)
        self._reply = reply

    async def respond(self, choice: ApprovalChoice) -> None:
        """Send the decision; a request can be answered once."""
        await self._reply(choice)


class ClarifyRequest(BaseModel):
    """Questions the agent needs answered to continue the turn."""

    type: Literal[ServerRequestType.CLARIFY] = ServerRequestType.CLARIFY
    payload: ClarifyRequestParams
    _reply: Callable[[Answers], Awaitable[None]] = PrivateAttr()

    def __init__(
        self,
        *,
        payload: ClarifyRequestParams,
        reply: Callable[[Answers], Awaitable[None]],
    ) -> None:
        super().__init__(payload=payload)
        self._reply = reply

    async def respond(self, *, answers: Mapping[str, str | None]) -> None:
        """Send one answer per question id; a request can be answered once."""
        await self._reply(dict(answers))


TurnEvent = Annotated[
    GatewayEvent | ApprovalRequest | ClarifyRequest, Field(discriminator="type")
]
