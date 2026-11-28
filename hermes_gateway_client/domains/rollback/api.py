# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    RollbackDiffParams,
    RollbackDiffResult,
    RollbackListParams,
    RollbackListResult,
    RollbackRestoreParams,
    RollbackRestoreResult,
    RollbackSessionDiffParams,
    RollbackSessionDiffResult,
)


class RollbackCommand(StrEnum):
    DIFF = "rollback.diff"
    LIST = "rollback.list"
    RESTORE = "rollback.restore"
    SESSION_DIFF = "rollback.session_diff"


class RollbackApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def diff(
        self,
        *,
        session_id: str,
        hash: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> RollbackDiffResult:
        """Diff between a checkpoint and the working tree, with an ANSI rendering
        sized to the TUI."""
        rpc_reply = await self._executor.execute(
            method=RollbackCommand.DIFF,
            params=RollbackDiffParams.from_fields(
                session_id=session_id, hash=hash, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(RollbackDiffResult, rpc_reply)

    async def list(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        undo_since: float | None | MISSING = MISSING,
        undo_message_id: int | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> RollbackListResult:
        """Checkpoints for the session's cwd; ``enabled: false`` when checkpointing
        is off."""
        rpc_reply = await self._executor.execute(
            method=RollbackCommand.LIST,
            params=RollbackListParams.from_fields(
                session_id=session_id,
                profile=profile,
                undo_since=undo_since,
                undo_message_id=undo_message_id,
            ),
            timeout=timeout,
        )
        return decode_result(RollbackListResult, rpc_reply)

    async def restore(
        self,
        *,
        session_id: str,
        hash: str,
        file_path: str | None | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        all: bool | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> RollbackRestoreResult:
        """Restore the working tree (or one file) to a checkpoint by hash or
        1-based index."""
        rpc_reply = await self._executor.execute(
            method=RollbackCommand.RESTORE,
            params=RollbackRestoreParams.from_fields(
                session_id=session_id,
                hash=hash,
                file_path=file_path,
                profile=profile,
                all=all,
            ),
            timeout=timeout,
        )
        return decode_result(RollbackRestoreResult, rpc_reply)

    async def session_diff(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> RollbackSessionDiffResult:
        """The classic CLI's /diff session: everything changed since the session's
        earliest retained checkpoint, as data for its terminal renderer."""
        rpc_reply = await self._executor.execute(
            method=RollbackCommand.SESSION_DIFF,
            params=RollbackSessionDiffParams.from_fields(
                session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(RollbackSessionDiffResult, rpc_reply)
