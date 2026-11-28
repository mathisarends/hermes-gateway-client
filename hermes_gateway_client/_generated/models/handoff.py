# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field


class HandoffFailParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    error: Annotated[str | None, Field(title="Error")] = None


class HandoffFailResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    failed: Annotated[bool, Field(title="Failed")]
    state: Annotated[str, Field(title="State")]


class HandoffRequestParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    platform: Annotated[str, Field(title="Platform")]


class HandoffRequestResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    queued: Annotated[bool, Field(title="Queued")]
    session_key: Annotated[str, Field(title="Session Key")]
    platform: Annotated[str, Field(title="Platform")]
    home_name: Annotated[str, Field(title="Home Name")]


class HandoffStateResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    state: Annotated[str, Field(title="State")]
    platform: Annotated[str, Field(title="Platform")]
    error: Annotated[str, Field(title="Error")]
