# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field


class ActiveSubagent(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    subagent_id: Annotated[str, Field(title="Subagent Id")]
    parent_id: Annotated[str | None, Field(title="Parent Id")] = None
    depth: Annotated[int | None, Field(title="Depth")] = None
    goal: Annotated[str | None, Field(title="Goal")] = None
    delegation_id: Annotated[str | None, Field(title="Delegation Id")] = None
    model: Annotated[str | None, Field(title="Model")] = None
    started_at: Annotated[float | None, Field(title="Started At")] = None
    status: Annotated[str | None, Field(title="Status")] = None
    tool_count: Annotated[int | None, Field(title="Tool Count")] = None
    owner_agent_session_id: Annotated[
        str | None, Field(title="Owner Agent Session Id")
    ] = None


class DelegationPauseParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    paused: Annotated[bool, Field(title="Paused")] = True


class DelegationPauseResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    paused: Annotated[bool, Field(title="Paused")]


class DelegationStatusResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    active: Annotated[list[ActiveSubagent], Field(title="Active")]
    paused: Annotated[bool, Field(title="Paused")]
    max_spawn_depth: Annotated[int, Field(title="Max Spawn Depth")]
    max_concurrent_children: Annotated[int, Field(title="Max Concurrent Children")]
