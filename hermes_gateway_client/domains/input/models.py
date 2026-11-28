# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.rpc import RequestParams


class InputDetectDropParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    text: Annotated[str | None, Field(title="Text")] = None


class InputDetectDropResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    name: Annotated[str | None, Field(title="Name")] = None
    width: Annotated[int | None, Field(title="Width")] = None
    height: Annotated[int | None, Field(title="Height")] = None
    token_estimate: Annotated[int | None, Field(title="Token Estimate")] = None
    matched: Annotated[bool, Field(title="Matched")]
    is_image: Annotated[bool | None, Field(title="Is Image")] = None
    path: Annotated[str | None, Field(title="Path")] = None
    count: Annotated[int | None, Field(title="Count")] = None
    text: Annotated[str | None, Field(title="Text")] = None
