# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any

from pydantic import Field

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams
from hermes_gateway_client.domains.models import UndoRollbackHint


class RollbackCheckpoint(IncomingModel):
    hash: str = ""
    timestamp: str = ""
    message: str = ""


class RollbackDiffParams(RequestParams):
    session_id: str
    hash: str
    profile: str | None = None


class RollbackDiffResult(IncomingModel):
    stat: str = ""
    diff: str = ""
    rendered: str | None = None


class RollbackListParams(RequestParams):
    session_id: str
    profile: str | None = None
    undo_since: float | None = None
    undo_message_id: int | None = None


class RollbackRestoreParams(RequestParams):
    session_id: str
    hash: str
    file_path: str | None = None
    profile: str | None = None
    all: bool | None = None


class RollbackRestoreResult(IncomingModel):
    success: bool
    restored_to: str | None = None
    reason: str | None = None
    directory: str | None = None
    file: str | None = None
    restored_files: Annotated[list[str] | None, Field(title="Restored Files")] = None
    skipped_user_edits: Annotated[
        list[str] | None, Field(title="Skipped User Edits")
    ] = None
    skipped_oversize: Annotated[list[str] | None, Field(title="Skipped Oversize")] = (
        None
    )
    failed_deletes: Annotated[list[str] | None, Field(title="Failed Deletes")] = None
    history_removed: int | None = None
    error: str | None = None
    debug: Any = None


class RollbackSessionDiffParams(RequestParams):
    session_id: str
    profile: str | None = None


class RollbackSessionDiffResult(IncomingModel):
    enabled: bool
    success: bool = False
    stat: str = ""
    diff: str = ""
    diff_lines: int = 0
    empty: bool = False
    error: str | None = None


class RollbackListResult(IncomingModel):
    enabled: bool
    checkpoints: Annotated[
        list[RollbackCheckpoint] | MISSING, Field(title="Checkpoints")
    ] = MISSING
    undo_hint: UndoRollbackHint | None = None
