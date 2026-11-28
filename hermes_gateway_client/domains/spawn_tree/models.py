# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any

from pydantic import Field

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams


class SpawnTreeEntry(IncomingModel):
    path: str
    session_id: str | None = None
    started_at: float | None = None
    finished_at: float | None = None
    label: str = ""
    count: int = 0


class SpawnTreeListParams(RequestParams):
    profile: str | None = None
    session_id: str | None = None
    cross_session: bool = False
    limit: int | None = None


class SpawnTreeListResult(IncomingModel):
    entries: Annotated[list[SpawnTreeEntry], Field(title="Entries")]


class SpawnTreeLoadParams(RequestParams):
    profile: str | None = None
    path: str


class SpawnTreeLoadResult(IncomingModel):
    session_id: str | None = None
    started_at: float | None = None
    finished_at: float | None = None
    label: str | None = None
    subagents: Annotated[list[dict[str, Any]] | MISSING, Field(title="Subagents")] = (
        MISSING
    )


class SpawnTreeSaveParams(RequestParams):
    profile: str | None = None
    subagents: Annotated[list[dict[str, Any]], Field(title="Subagents")]
    session_id: str | None = None
    started_at: float | None = None
    finished_at: float | None = None
    label: str | None = None


class SpawnTreeSaveResult(IncomingModel):
    path: str
    session_id: str
