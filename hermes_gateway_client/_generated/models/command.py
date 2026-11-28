# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field


class CommandDispatchParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    name: Annotated[str, Field(title="Name")]
    arg: Annotated[str | None, Field(title="Arg")] = None
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class CommandDispatchResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    type: Annotated[
        Literal["exec", "alias", "plugin", "send", "skill", "prefill"],
        Field(
            description="``apps/shared/src/slash.ts::parseCommandDispatch`` branches on this.",
            title="DispatchType",
        ),
    ]
    output: Annotated[str | None, Field(title="Output")] = None
    target: Annotated[str | None, Field(title="Target")] = None
    message: Annotated[str | None, Field(title="Message")] = None
    notice: Annotated[str | None, Field(title="Notice")] = None
    display: Annotated[str | None, Field(title="Display")] = None
    name: Annotated[str | None, Field(title="Name")] = None
    status: Annotated[str | None, Field(title="Status")] = None


class CommandObserveParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    name: Annotated[str, Field(title="Name")]
    arg: Annotated[str | None, Field(title="Arg")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class CommandObserveResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    queued: Annotated[bool, Field(title="Queued")]


class CommandResolveParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    name: Annotated[str | None, Field(title="Name")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class CommandResolveResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    canonical: Annotated[str, Field(title="Canonical")]
    description: Annotated[str, Field(title="Description")]
    category: Annotated[str, Field(title="Category")]
