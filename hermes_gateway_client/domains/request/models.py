# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.rpc import RequestParams


class RequestAnswerParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    id: Annotated[str, Field(title="Id")]
    result: Annotated[dict[str, Any], Field(title="Result")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class RequestAnswerResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    status: Annotated[Literal["ok", "expired"], Field(title="ClarifyLockStatus")]


class RequestCancelPayload(BaseModel):
    model_config = ConfigDict(extra="allow")
    id: Annotated[str, Field(title="Id")]
    method: Annotated[str, Field(title="Method")]
    reason: Annotated[str, Field(title="Reason")]
