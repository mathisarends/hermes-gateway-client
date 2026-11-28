# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

import builtins
from enum import StrEnum
from typing import Any

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    SpawnTreeListParams,
    SpawnTreeListResult,
    SpawnTreeLoadParams,
    SpawnTreeLoadResult,
    SpawnTreeSaveParams,
    SpawnTreeSaveResult,
)


class SpawnTreeCommand(StrEnum):
    LIST = "spawn_tree.list"
    LOAD = "spawn_tree.load"
    SAVE = "spawn_tree.save"


class SpawnTreeApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def list(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        session_id: str | None | MISSING = MISSING,
        cross_session: bool | MISSING = MISSING,
        limit: int | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SpawnTreeListResult:
        """Saved spawn-tree snapshots, newest first."""
        rpc_reply = await self._executor.execute(
            method=SpawnTreeCommand.LIST,
            params=SpawnTreeListParams.from_fields(
                profile=profile,
                session_id=session_id,
                cross_session=cross_session,
                limit=limit,
            ),
            timeout=timeout,
        )
        return decode_result(SpawnTreeListResult, rpc_reply)

    async def load(
        self, *, path: str, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> SpawnTreeLoadResult:
        """Read one saved spawn-tree snapshot (path must be under the spawn-trees
        root)."""
        rpc_reply = await self._executor.execute(
            method=SpawnTreeCommand.LOAD,
            params=SpawnTreeLoadParams.from_fields(path=path, profile=profile),
            timeout=timeout,
        )
        return decode_result(SpawnTreeLoadResult, rpc_reply)

    async def save(
        self,
        *,
        subagents: builtins.list[dict[str, Any]],
        profile: str | None | MISSING = MISSING,
        session_id: str | None | MISSING = MISSING,
        started_at: float | None | MISSING = MISSING,
        finished_at: float | None | MISSING = MISSING,
        label: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SpawnTreeSaveResult:
        """Persist a finished delegation tree snapshot under the session's spawn-
        trees dir."""
        rpc_reply = await self._executor.execute(
            method=SpawnTreeCommand.SAVE,
            params=SpawnTreeSaveParams.from_fields(
                subagents=subagents,
                profile=profile,
                session_id=session_id,
                started_at=started_at,
                finished_at=finished_at,
                label=label,
            ),
            timeout=timeout,
        )
        return decode_result(SpawnTreeSaveResult, rpc_reply)
