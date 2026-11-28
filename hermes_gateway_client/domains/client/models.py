# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from hermes_gateway_client.domains.shared.models import CanonicalClientIdentity
from hermes_gateway_client.rpc import RequestParams


class Session(RootModel[str]):
    root: Annotated[str, Field(max_length=256, min_length=1)]


class ClientActivityParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    sessions: Annotated[list[Session], Field(max_length=16, title="Sessions")]
    idle_seconds: Annotated[float, Field(ge=0.0, title="Idle Seconds")]
    basis: Annotated[Literal["system", "page"], Field(title="Basis")]
    can_alert: Annotated[bool, Field(title="Can Alert")] = True
    away: Annotated[bool, Field(title="Away")] = False


class ClientCapabilitiesParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    server_requests: Annotated[bool, Field(title="Server Requests")] = False
    desktop_local: Annotated[bool, Field(title="Desktop Local")] = False
    client: CanonicalClientIdentity | None = None


class ClientCapabilitiesResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    server_requests: Annotated[list[str], Field(title="Server Requests")]
    declines_not_shown: Annotated[bool, Field(title="Declines Not Shown")] = False
    canonical_clarify_batch: Annotated[bool, Field(title="Canonical Clarify Batch")] = (
        False
    )
    client_activity: Annotated[bool, Field(title="Client Activity")] = False


class EmptyResult(BaseModel):
    model_config = ConfigDict(extra="allow")
