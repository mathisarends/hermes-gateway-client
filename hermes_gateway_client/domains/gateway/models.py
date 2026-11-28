# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.domains.shared.models import SkinPayload
from hermes_gateway_client.rpc import RequestParams


class GatewayCapabilitiesResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    per_session_exclusive_submit: Annotated[
        bool, Field(title="Per Session Exclusive Submit")
    ]


class PingParams(RequestParams):
    model_config = ConfigDict(extra="forbid")


class PingResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    pong: Annotated[bool, Field(title="Pong")]


class GatewayReadyPayload(BaseModel):
    model_config = ConfigDict(extra="allow")
    skin: SkinPayload
    change_events: Annotated[bool, Field(title="Change Events")]
    replay_epoch: Annotated[str, Field(title="Replay Epoch")]
    heartbeat: Annotated[bool | None, Field(title="Heartbeat")] = None
    session_authority: Annotated[bool | None, Field(title="Session Authority")] = None
