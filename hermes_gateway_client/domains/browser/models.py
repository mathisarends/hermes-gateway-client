# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._model import IncomingModel, RequestParams


class BrowserAction(RootModel[Literal["status", "connect", "disconnect"]]):
    root: Annotated[
        Literal["status", "connect", "disconnect"], Field(title="BrowserAction")
    ]


class BrowserManageParams(RequestParams):
    action: Annotated[
        Literal["status", "connect", "disconnect"], Field(title="BrowserAction")
    ] = "status"
    url: str | None = None
    session_id: str | None = None
    profile: str | None = None


class BrowserManageResult(IncomingModel):
    connected: bool
    url: str | None = None
    messages: Annotated[list[str] | None, Field(title="Messages")] = None


class BrowserProgressPayload(IncomingModel):
    message: str
    level: str
