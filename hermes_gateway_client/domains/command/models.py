# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field

from hermes_gateway_client._model import IncomingModel, RequestParams


class CommandDispatchParams(RequestParams):
    name: str
    arg: str | None = None
    session_id: str | None = None
    profile: str | None = None


class CommandDispatchResult(IncomingModel):
    type: Annotated[
        Literal["exec", "alias", "plugin", "send", "skill", "prefill"],
        Field(
            description="``apps/shared/src/slash.ts::parseCommandDispatch`` branches on this.",
            title="DispatchType",
        ),
    ]
    output: str | None = None
    target: str | None = None
    message: str | None = None
    notice: str | None = None
    display: str | None = None
    name: str | None = None
    status: str | None = None


class CommandObserveParams(RequestParams):
    session_id: str
    name: str
    arg: str | None = None
    profile: str | None = None


class CommandObserveResult(IncomingModel):
    queued: bool


class CommandResolveParams(RequestParams):
    name: str | None = None
    profile: str | None = None


class CommandResolveResult(IncomingModel):
    canonical: str
    description: str
    category: str
