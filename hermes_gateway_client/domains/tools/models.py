# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from hermes_gateway_client.domains.shared.models import SessionLiveInfo
from hermes_gateway_client.rpc import RequestParams


class ToolShowRow(BaseModel):
    model_config = ConfigDict(extra="allow")
    name: Annotated[str, Field(title="Name")]
    description: Annotated[str, Field(title="Description")]


class ToolShowSection(BaseModel):
    model_config = ConfigDict(extra="allow")
    name: Annotated[str, Field(title="Name")]
    tools: Annotated[list[ToolShowRow], Field(title="Tools")]


class ToolsAction(RootModel[Literal["enable", "disable"]]):
    root: Annotated[Literal["enable", "disable"], Field(title="ToolsAction")]


class ToolsConfigureParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    action: Annotated[Literal["enable", "disable"], Field(title="ToolsAction")]
    names: Annotated[list[str], Field(title="Names")]
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class ToolsShowResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    sections: Annotated[list[ToolShowSection], Field(title="Sections")]
    total: Annotated[int, Field(title="Total")]


class ToolsConfigureResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    changed: Annotated[list[str], Field(title="Changed")]
    enabled_toolsets: Annotated[list[str], Field(title="Enabled Toolsets")]
    info: SessionLiveInfo | None = None
    missing_servers: Annotated[list[str], Field(title="Missing Servers")]
    reset: Annotated[bool, Field(title="Reset")]
    unknown: Annotated[list[str], Field(title="Unknown")]
