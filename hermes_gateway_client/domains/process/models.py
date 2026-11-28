# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams


class ProcessEntry(IncomingModel):
    session_id: str
    command: str = ""
    cwd: str | None = None
    pid: int | None = None
    owner_task_id: str | None = None
    started_at: str | None = None
    uptime_seconds: int | None = None
    status: str = "running"
    output_preview: str = ""
    output_tail: str | None = None
    session_scoped: bool | None = None
    watch_patterns: Annotated[list[str] | None, Field(title="Watch Patterns")] = None
    watch_hit: bool | None = None
    notify_on_complete: bool | None = None
    exit_code: int | None = None
    exited_at: float | None = None
    started_epoch: float | None = None
    completion_reason: str | None = None
    detached: bool | None = None


class ProcessKillParams(RequestParams):
    session_id: str
    process_id: str
    profile: str | None = None


class ProcessKillResult(IncomingModel):
    status: Annotated[
        Literal["killed", "already_exited", "not_found", "error"],
        Field(title="ProcessKillStatus"),
    ]
    session_id: str | None = None
    command: str | None = None
    exit_code: int | None = None
    completion_reason: str | None = None
    termination_source: str | None = None
    output: str | None = None
    error: str | None = None


class ProcessKillStatus(
    RootModel[Literal["killed", "already_exited", "not_found", "error"]]
):
    root: Annotated[
        Literal["killed", "already_exited", "not_found", "error"],
        Field(title="ProcessKillStatus"),
    ]


class ProcessListParams(RequestParams):
    session_id: str
    profile: str | None = None


class ProcessListResult(IncomingModel):
    processes: Annotated[list[ProcessEntry] | MISSING, Field(title="Processes")] = (
        MISSING
    )


class ProcessStopParams(RequestParams):
    session_id: str | None = None
    profile: str | None = None


class ProcessStopResult(IncomingModel):
    killed: int
    delegations: int = 0
