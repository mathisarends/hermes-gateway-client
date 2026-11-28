# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import Field

from hermes_gateway_client._model import IncomingModel, RequestParams


class ActiveSubagent(IncomingModel):
    subagent_id: str
    parent_id: str | None = None
    depth: int | None = None
    goal: str | None = None
    delegation_id: str | None = None
    model: str | None = None
    started_at: float | None = None
    status: str | None = None
    tool_count: int | None = None
    owner_agent_session_id: str | None = None


class DelegationPauseParams(RequestParams):
    profile: str | None = None
    paused: bool = True


class DelegationPauseResult(IncomingModel):
    paused: bool


class DelegationStatusResult(IncomingModel):
    active: Annotated[list[ActiveSubagent], Field(title="Active")]
    paused: bool
    max_spawn_depth: int
    max_concurrent_children: int
