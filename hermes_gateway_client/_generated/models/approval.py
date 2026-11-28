# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from ._missing import MISSING
from .shared import PendingApproval


class ApprovalAccessLevel(RootModel[Literal["read", "read_write"]]):
    root: Annotated[Literal["read", "read_write"], Field(title="ApprovalAccessLevel")]


class ApprovalCancelledPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    stored_session_id: Annotated[str, Field(title="Stored Session Id")]
    reason: Annotated[str, Field(title="Reason")]
    cancelled_count: Annotated[int, Field(title="Cancelled Count")]
    request_ids: Annotated[list[str], Field(title="Request Ids")]


class ApprovalKind(RootModel[Literal["command", "access", "network"]]):
    root: Annotated[
        Literal["command", "access", "network"], Field(title="ApprovalKind")
    ]


class ApprovalPendingParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class ApprovalReceivedParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    request_id: Annotated[str, Field(title="Request Id")]


class ApprovalReceivedResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    acknowledged: Annotated[bool, Field(title="Acknowledged")]


class ApprovalRequestParams(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    request_id: Annotated[str, Field(title="Request Id")]
    command: Annotated[str, Field(title="Command")] = ""
    description: Annotated[str, Field(title="Description")] = ""
    choices: Annotated[
        list[Literal["once", "session", "always", "deny"]] | MISSING,
        Field(title="Choices"),
    ] = MISSING
    allow_permanent: Annotated[bool | None, Field(title="Allow Permanent")] = None
    allow_session: Annotated[bool | None, Field(title="Allow Session")] = None
    smart_denied: Annotated[bool | None, Field(title="Smart Denied")] = None
    tool_name: Annotated[str | None, Field(title="Tool Name")] = None
    gateway_session_id: Annotated[str | None, Field(title="Gateway Session Id")] = None
    kind: Literal["command", "access", "network"] | None = None
    path: Annotated[str | None, Field(title="Path")] = None
    access: Literal["read", "read_write"] | None = None
    host: Annotated[str | None, Field(title="Host")] = None
    label: Annotated[str | None, Field(title="Label")] = None
    risk: Annotated[str | None, Field(title="Risk")] = None


class ApprovalRespondParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    choice: Annotated[str | None, Field(title="Choice")] = None
    all: Annotated[bool | None, Field(title="All")] = None
    request_id: Annotated[str | None, Field(title="Request Id")] = None
    reason: Annotated[str | None, Field(title="Reason")] = None


class ApprovalRespondResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    resolved: Annotated[int, Field(title="Resolved")]


class ApprovalResult(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    choice: Annotated[
        Literal["once", "session", "always", "deny"], Field(title="ApprovalChoice")
    ]
    all: Annotated[bool | None, Field(title="All")] = None
    reason: Annotated[str | None, Field(title="Reason")] = None


class CanonicalApprovalParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    session_id: Annotated[str, Field(title="Session Id")]
    execution_generation: Annotated[int, Field(title="Execution Generation")]
    prompt_id: Annotated[str, Field(title="Prompt Id")]
    choice: Annotated[str, Field(title="Choice")]


class ApprovalPendingResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    approvals: Annotated[list[PendingApproval], Field(title="Approvals")]
