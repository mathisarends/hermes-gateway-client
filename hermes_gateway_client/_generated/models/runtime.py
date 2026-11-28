# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from .shared import SkinPayload


class RuntimeDescribeParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )


class SessionCreateDescriptor(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    sources: Annotated[list[str], Field(title="Sources")]
    parameters: Annotated[list[str], Field(title="Parameters")]


class RuntimeDescribeResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    instance_id: Annotated[str, Field(title="Instance Id")]
    profile_id: Annotated[str, Field(title="Profile Id")]
    authority_epoch: Annotated[int, Field(title="Authority Epoch")]
    capabilities: Annotated[list[str], Field(title="Capabilities")]
    session_create: SessionCreateDescriptor
    skin: SkinPayload | None = None
