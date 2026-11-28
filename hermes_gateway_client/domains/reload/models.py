# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._model import IncomingModel, RequestParams


class ReloadEnvParams(RequestParams):
    session_id: str | None = None
    profile: str | None = None


class ReloadEnvResult(IncomingModel):
    updated: int


class ReloadMcpParams(RequestParams):
    session_id: str | None = None
    confirm: bool = False
    always: bool = False
    rev: str | None = None


class ReloadMcpResult(IncomingModel):
    status: Annotated[
        Literal["confirm_required", "reloaded"], Field(title="ReloadMcpStatus")
    ]
    message: str | None = None
    loaded_rev: str | None = None
    coalesced: bool | None = None
    turn_isolation: bool | None = None
    host_ack: Any = None
    session: Literal["applied", "unchanged", "busy"] | None = None
    unavailable: Annotated[list[str] | None, Field(title="Unavailable")] = None
    session_servers: Annotated[list[str] | None, Field(title="Session Servers")] = None


class ReloadMcpSession(RootModel[Literal["applied", "unchanged", "busy"]]):
    root: Annotated[
        Literal["applied", "unchanged", "busy"], Field(title="ReloadMcpSession")
    ]


class ReloadMcpStatus(RootModel[Literal["confirm_required", "reloaded"]]):
    root: Annotated[
        Literal["confirm_required", "reloaded"], Field(title="ReloadMcpStatus")
    ]
