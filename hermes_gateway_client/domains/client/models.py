# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._model import IncomingModel, RequestParams
from hermes_gateway_client.domains.models import CanonicalClientIdentity


class Session(RootModel[str]):
    root: Annotated[str, Field(max_length=256, min_length=1)]


class ClientActivityParams(RequestParams):
    sessions: Annotated[list[Session], Field(max_length=16, title="Sessions")]
    idle_seconds: Annotated[float, Field(ge=0.0)]
    basis: Literal["system", "page"]
    can_alert: bool = True
    away: bool = False


class ClientCapabilitiesParams(RequestParams):
    server_requests: bool = False
    desktop_local: bool = False
    client: CanonicalClientIdentity | None = None


class ClientCapabilitiesResult(IncomingModel):
    server_requests: Annotated[list[str], Field(title="Server Requests")]
    declines_not_shown: bool = False
    canonical_clarify_batch: bool = False
    client_activity: bool = False


class EmptyResult(IncomingModel):
    pass
