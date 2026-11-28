# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class BotRelayDeliverParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    id: Annotated[str, Field(title="Id")]
    profile: Annotated[str, Field(title="Profile")]
    message: Annotated[str, Field(title="Message")]
    from_profile: Annotated[str | None, Field(title="From Profile")] = None
    from_handle: Annotated[str | None, Field(title="From Handle")] = None
    from_connection: Annotated[str | None, Field(title="From Connection")] = None


class BotRelayDeliverResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    status: Annotated[str, Field(title="Status")]
    delivery_id: Annotated[str, Field(title="Delivery Id")]
    profile_home: Annotated[str, Field(title="Profile Home")]
    session_id: Annotated[str, Field(title="Session Id")]
    admission_id: Annotated[str | None, Field(title="Admission Id")] = None
    refused: Annotated[Literal[True] | None, Field(title="Refused")] = None
    message: Annotated[str, Field(title="Message")]
    reply: Annotated[str | None, Field(title="Reply")] = None
    retry_admission_id: Annotated[str | None, Field(title="Retry Admission Id")] = None
    error: Annotated[str | None, Field(title="Error")] = None
    reason: Annotated[str | None, Field(title="Reason")] = None
    target_state: Annotated[
        Literal["idle", "working", "waiting_approval", "waiting_clarify", "paused"]
        | None,
        Field(title="Target State"),
    ] = None


class BotRelayOutboxDrainParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None


class BotRelayReplyParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    id: Annotated[str, Field(title="Id")]
    reply: Annotated[str | None, Field(title="Reply")] = None
    error: Annotated[str | None, Field(title="Error")] = None
    reason: Annotated[str | None, Field(title="Reason")] = None


class BotRelayRosterSyncResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    count: Annotated[int, Field(title="Count")]


class CanonicalBotCancelParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    id: Annotated[str, Field(title="Id")]
    author_id: Annotated[str | None, Field(title="Author Id")] = None


class CanonicalBotCancelResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    delivery_id: Annotated[str, Field(title="Delivery Id")]
    status: Annotated[
        Literal["cancelled", "stopping", "finished"], Field(title="Status")
    ]
    receipt_status: Annotated[str, Field(title="Receipt Status")]


class CanonicalBotDeliverParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    message: Annotated[str, Field(title="Message")]
    id: Annotated[str, Field(title="Id")]
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    author: Annotated[dict[str, Any] | None, Field(title="Author")] = None
    notification_category: Annotated[
        str | None, Field(title="Notification Category")
    ] = None


class RelayAgentRow(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    handle: Annotated[str | None, Field(title="Handle")] = None
    connection_id: Annotated[str | None, Field(title="Connection Id")] = None
    connection_label: Annotated[str | None, Field(title="Connection Label")] = None
    title: Annotated[str | None, Field(title="Title")] = None
    description: Annotated[str | None, Field(title="Description")] = None
    online: Annotated[bool | None, Field(title="Online")] = None


class RelayEnvelope(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    created_at: Annotated[int | float, Field(title="Created At")]
    from_profile: Annotated[str, Field(title="From Profile")]
    from_handle: Annotated[str, Field(title="From Handle")]
    target_connection: Annotated[str, Field(title="Target Connection")]
    target_profile: Annotated[str, Field(title="Target Profile")]
    target_handle: Annotated[str, Field(title="Target Handle")]
    message: Annotated[str, Field(title="Message")]


class BotRelayOutboxDrainResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    envelopes: Annotated[list[RelayEnvelope], Field(title="Envelopes")]


class BotRelayRosterSyncParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    agents: Annotated[list[RelayAgentRow] | None, Field(title="Agents")] = None
