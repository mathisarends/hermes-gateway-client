# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from hermes_gateway_client.rpc import RequestParams


class ReloadEnvParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class ReloadEnvResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    updated: Annotated[int, Field(title="Updated")]


class ReloadMcpParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    confirm: Annotated[bool, Field(title="Confirm")] = False
    always: Annotated[bool, Field(title="Always")] = False
    rev: Annotated[str | None, Field(title="Rev")] = None


class ReloadMcpResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    status: Annotated[
        Literal["confirm_required", "reloaded"], Field(title="ReloadMcpStatus")
    ]
    message: Annotated[str | None, Field(title="Message")] = None
    loaded_rev: Annotated[str | None, Field(title="Loaded Rev")] = None
    coalesced: Annotated[bool | None, Field(title="Coalesced")] = None
    turn_isolation: Annotated[bool | None, Field(title="Turn Isolation")] = None
    host_ack: Annotated[Any, Field(title="Host Ack")] = None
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
