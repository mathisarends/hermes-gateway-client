# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from hermes_gateway_client.rpc import RequestParams


class BrowserAction(RootModel[Literal["status", "connect", "disconnect"]]):
    root: Annotated[
        Literal["status", "connect", "disconnect"], Field(title="BrowserAction")
    ]


class BrowserManageParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    action: Annotated[
        Literal["status", "connect", "disconnect"], Field(title="BrowserAction")
    ] = "status"
    url: Annotated[str | None, Field(title="Url")] = None
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class BrowserManageResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    connected: Annotated[bool, Field(title="Connected")]
    url: Annotated[str | None, Field(title="Url")] = None
    messages: Annotated[list[str] | None, Field(title="Messages")] = None


class BrowserProgressPayload(BaseModel):
    model_config = ConfigDict(extra="allow")
    message: Annotated[str, Field(title="Message")]
    level: Annotated[str, Field(title="Level")]
