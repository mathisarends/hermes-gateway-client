# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams
from hermes_gateway_client.domains.models import PendingApproval


class ApprovalAccessLevel(RootModel[Literal["read", "read_write"]]):
    root: Annotated[Literal["read", "read_write"], Field(title="ApprovalAccessLevel")]


class ApprovalCancelledPayload(IncomingModel):
    session_id: str
    stored_session_id: str
    reason: str
    cancelled_count: int
    request_ids: Annotated[list[str], Field(title="Request Ids")]


class ApprovalKind(RootModel[Literal["command", "access", "network"]]):
    root: Annotated[
        Literal["command", "access", "network"], Field(title="ApprovalKind")
    ]


class ApprovalPendingParams(RequestParams):
    session_id: str
    profile: str | None = None


class ApprovalReceivedParams(RequestParams):
    session_id: str
    profile: str | None = None
    request_id: str


class ApprovalReceivedResult(IncomingModel):
    acknowledged: bool


class ApprovalRequestParams(IncomingModel):
    session_id: str
    request_id: str
    command: str = ""
    description: str = ""
    choices: Annotated[
        list[Literal["once", "session", "always", "deny"]] | MISSING,
        Field(title="Choices"),
    ] = MISSING
    allow_permanent: bool | None = None
    allow_session: bool | None = None
    smart_denied: bool | None = None
    tool_name: str | None = None
    gateway_session_id: str | None = None
    kind: Literal["command", "access", "network"] | None = None
    path: str | None = None
    access: Literal["read", "read_write"] | None = None
    host: str | None = None
    label: str | None = None
    risk: str | None = None


class ApprovalRespondParams(RequestParams):
    session_id: str
    profile: str | None = None
    choice: str | None = None
    all: bool | None = None
    request_id: str | None = None
    reason: str | None = None


class ApprovalRespondResult(IncomingModel):
    resolved: int


class ApprovalResult(BaseModel):
    model_config = ConfigDict(extra="forbid")
    choice: Annotated[
        Literal["once", "session", "always", "deny"], Field(title="ApprovalChoice")
    ]
    all: bool | None = None
    reason: str | None = None


class CanonicalApprovalParams(RequestParams):
    profile: str | None = None
    session_id: str
    execution_generation: int
    prompt_id: str
    choice: str


class ApprovalPendingResult(IncomingModel):
    approvals: Annotated[list[PendingApproval], Field(title="Approvals")]
