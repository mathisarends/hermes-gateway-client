# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from ._missing import MISSING


class ProcessEntry(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    command: Annotated[str, Field(title="Command")] = ""
    cwd: Annotated[str | None, Field(title="Cwd")] = None
    pid: Annotated[int | None, Field(title="Pid")] = None
    owner_task_id: Annotated[str | None, Field(title="Owner Task Id")] = None
    started_at: Annotated[str | None, Field(title="Started At")] = None
    uptime_seconds: Annotated[int | None, Field(title="Uptime Seconds")] = None
    status: Annotated[str, Field(title="Status")] = "running"
    output_preview: Annotated[str, Field(title="Output Preview")] = ""
    output_tail: Annotated[str | None, Field(title="Output Tail")] = None
    session_scoped: Annotated[bool | None, Field(title="Session Scoped")] = None
    watch_patterns: Annotated[list[str] | None, Field(title="Watch Patterns")] = None
    watch_hit: Annotated[bool | None, Field(title="Watch Hit")] = None
    notify_on_complete: Annotated[bool | None, Field(title="Notify On Complete")] = None
    exit_code: Annotated[int | None, Field(title="Exit Code")] = None
    exited_at: Annotated[float | None, Field(title="Exited At")] = None
    started_epoch: Annotated[float | None, Field(title="Started Epoch")] = None
    completion_reason: Annotated[str | None, Field(title="Completion Reason")] = None
    detached: Annotated[bool | None, Field(title="Detached")] = None


class ProcessKillParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    process_id: Annotated[str, Field(title="Process Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class ProcessKillResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    status: Annotated[
        Literal["killed", "already_exited", "not_found", "error"],
        Field(title="ProcessKillStatus"),
    ]
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    command: Annotated[str | None, Field(title="Command")] = None
    exit_code: Annotated[int | None, Field(title="Exit Code")] = None
    completion_reason: Annotated[str | None, Field(title="Completion Reason")] = None
    termination_source: Annotated[str | None, Field(title="Termination Source")] = None
    output: Annotated[str | None, Field(title="Output")] = None
    error: Annotated[str | None, Field(title="Error")] = None


class ProcessKillStatus(
    RootModel[Literal["killed", "already_exited", "not_found", "error"]]
):
    root: Annotated[
        Literal["killed", "already_exited", "not_found", "error"],
        Field(title="ProcessKillStatus"),
    ]


class ProcessListParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class ProcessListResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    processes: Annotated[list[ProcessEntry] | MISSING, Field(title="Processes")] = (
        MISSING
    )


class ProcessStopParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class ProcessStopResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    killed: Annotated[int, Field(title="Killed")]
    delegations: Annotated[int, Field(title="Delegations")] = 0
