# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any

from pydantic import BaseModel, ConfigDict, Field

from ._missing import MISSING
from .shared import UndoRollbackHint


class RollbackCheckpoint(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    hash: Annotated[str, Field(title="Hash")] = ""
    timestamp: Annotated[str, Field(title="Timestamp")] = ""
    message: Annotated[str, Field(title="Message")] = ""


class RollbackDiffParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    hash: Annotated[str, Field(title="Hash")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class RollbackDiffResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    stat: Annotated[str, Field(title="Stat")] = ""
    diff: Annotated[str, Field(title="Diff")] = ""
    rendered: Annotated[str | None, Field(title="Rendered")] = None


class RollbackListParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    undo_since: Annotated[float | None, Field(title="Undo Since")] = None
    undo_message_id: Annotated[int | None, Field(title="Undo Message Id")] = None


class RollbackRestoreParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    hash: Annotated[str, Field(title="Hash")]
    file_path: Annotated[str | None, Field(title="File Path")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None
    all: Annotated[bool | None, Field(title="All")] = None


class RollbackRestoreResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    success: Annotated[bool, Field(title="Success")]
    restored_to: Annotated[str | None, Field(title="Restored To")] = None
    reason: Annotated[str | None, Field(title="Reason")] = None
    directory: Annotated[str | None, Field(title="Directory")] = None
    file: Annotated[str | None, Field(title="File")] = None
    restored_files: Annotated[list[str] | None, Field(title="Restored Files")] = None
    skipped_user_edits: Annotated[
        list[str] | None, Field(title="Skipped User Edits")
    ] = None
    skipped_oversize: Annotated[list[str] | None, Field(title="Skipped Oversize")] = (
        None
    )
    failed_deletes: Annotated[list[str] | None, Field(title="Failed Deletes")] = None
    history_removed: Annotated[int | None, Field(title="History Removed")] = None
    error: Annotated[str | None, Field(title="Error")] = None
    debug: Annotated[Any, Field(title="Debug")] = None


class RollbackSessionDiffParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class RollbackSessionDiffResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    enabled: Annotated[bool, Field(title="Enabled")]
    success: Annotated[bool, Field(title="Success")] = False
    stat: Annotated[str, Field(title="Stat")] = ""
    diff: Annotated[str, Field(title="Diff")] = ""
    diff_lines: Annotated[int, Field(title="Diff Lines")] = 0
    empty: Annotated[bool, Field(title="Empty")] = False
    error: Annotated[str | None, Field(title="Error")] = None


class RollbackListResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    enabled: Annotated[bool, Field(title="Enabled")]
    checkpoints: Annotated[
        list[RollbackCheckpoint] | MISSING, Field(title="Checkpoints")
    ] = MISSING
    undo_hint: UndoRollbackHint | None = None
