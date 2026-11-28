# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any

from pydantic import BaseModel, ConfigDict, Field

from ._missing import MISSING


class SpawnTreeEntry(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    path: Annotated[str, Field(title="Path")]
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    started_at: Annotated[float | None, Field(title="Started At")] = None
    finished_at: Annotated[float | None, Field(title="Finished At")] = None
    label: Annotated[str, Field(title="Label")] = ""
    count: Annotated[int, Field(title="Count")] = 0


class SpawnTreeListParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    cross_session: Annotated[bool, Field(title="Cross Session")] = False
    limit: Annotated[int | None, Field(title="Limit")] = None


class SpawnTreeListResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    entries: Annotated[list[SpawnTreeEntry], Field(title="Entries")]


class SpawnTreeLoadParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    path: Annotated[str, Field(title="Path")]


class SpawnTreeLoadResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    started_at: Annotated[float | None, Field(title="Started At")] = None
    finished_at: Annotated[float | None, Field(title="Finished At")] = None
    label: Annotated[str | None, Field(title="Label")] = None
    subagents: Annotated[list[dict[str, Any]] | MISSING, Field(title="Subagents")] = (
        MISSING
    )


class SpawnTreeSaveParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    subagents: Annotated[list[dict[str, Any]], Field(title="Subagents")]
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    started_at: Annotated[float | None, Field(title="Started At")] = None
    finished_at: Annotated[float | None, Field(title="Finished At")] = None
    label: Annotated[str | None, Field(title="Label")] = None


class SpawnTreeSaveResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    path: Annotated[str, Field(title="Path")]
    session_id: Annotated[str, Field(title="Session Id")]
