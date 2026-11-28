"""Interactive server requests yielded by a conversation turn."""

from collections.abc import Awaitable, Callable, Mapping
from typing import Annotated, Literal

from pydantic import BaseModel, Field, PrivateAttr

from hermes_gateway_client.models import ApprovalRequestParams, ClarifyRequestParams

from .notifications import GatewayEvent, ServerRequestType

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
