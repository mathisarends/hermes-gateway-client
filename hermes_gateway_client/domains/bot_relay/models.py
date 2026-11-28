# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client._model import IncomingModel, RequestParams


class BotRelayDeliverParams(RequestParams):
    id: str
    profile: str
    message: str
    from_profile: str | None = None
    from_handle: str | None = None
    from_connection: str | None = None


class BotRelayDeliverResult(IncomingModel):
    status: str
    delivery_id: str
    profile_home: str
    session_id: str
    admission_id: str | None = None
    refused: Literal[True] | None = None
    message: str
    reply: str | None = None
    retry_admission_id: str | None = None
    error: str | None = None
    reason: str | None = None
    target_state: (
        Literal["idle", "working", "waiting_approval", "waiting_clarify", "paused"]
        | None
    ) = None


class BotRelayOutboxDrainParams(RequestParams):
    profile: str | None = None


class BotRelayReplyParams(RequestParams):
    profile: str | None = None
    id: str
    reply: str | None = None
    error: str | None = None
    reason: str | None = None


class BotRelayRosterSyncResult(IncomingModel):
    count: int


class CanonicalBotCancelParams(RequestParams):
    profile: str | None = None
    id: str
    author_id: str | None = None


class CanonicalBotCancelResult(IncomingModel):
    delivery_id: str
    status: Literal["cancelled", "stopping", "finished"]
    receipt_status: str


class CanonicalBotDeliverParams(RequestParams):
    profile: str | None = None
    message: str
    id: str
    session_id: str | None = None
    author: Annotated[dict[str, Any] | None, Field(title="Author")] = None
    notification_category: str | None = None


class RelayAgentRow(BaseModel):
    model_config = ConfigDict(extra="forbid")
    profile: str | None = None
    handle: str | None = None
    connection_id: str | None = None
    connection_label: str | None = None
    title: str | None = None
    description: str | None = None
    online: bool | None = None


class RelayEnvelope(IncomingModel):
    id: str
    created_at: int | float
    from_profile: str
    from_handle: str
    target_connection: str
    target_profile: str
    target_handle: str
    message: str


class BotRelayOutboxDrainResult(IncomingModel):
    envelopes: Annotated[list[RelayEnvelope], Field(title="Envelopes")]


class BotRelayRosterSyncParams(RequestParams):
    profile: str | None = None
    agents: Annotated[list[RelayAgentRow] | None, Field(title="Agents")] = None
