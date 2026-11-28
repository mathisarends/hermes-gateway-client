# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._model import IncomingModel, RequestParams
from hermes_gateway_client.domains.models import SessionLiveInfo


class ToolShowRow(IncomingModel):
    name: str
    description: str


class ToolShowSection(IncomingModel):
    name: str
    tools: Annotated[list[ToolShowRow], Field(title="Tools")]


class ToolsAction(RootModel[Literal["enable", "disable"]]):
    root: Annotated[Literal["enable", "disable"], Field(title="ToolsAction")]


class ToolsConfigureParams(RequestParams):
    action: Annotated[Literal["enable", "disable"], Field(title="ToolsAction")]
    names: Annotated[list[str], Field(title="Names")]
    session_id: str | None = None
    profile: str | None = None


class ToolsShowResult(IncomingModel):
    sections: Annotated[list[ToolShowSection], Field(title="Sections")]
    total: int


class ToolsConfigureResult(IncomingModel):
    changed: Annotated[list[str], Field(title="Changed")]
    enabled_toolsets: Annotated[list[str], Field(title="Enabled Toolsets")]
    info: SessionLiveInfo | None = None
    missing_servers: Annotated[list[str], Field(title="Missing Servers")]
    reset: bool
    unknown: Annotated[list[str], Field(title="Unknown")]
