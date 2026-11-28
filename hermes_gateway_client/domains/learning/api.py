# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    LearningDetailResult,
    LearningEditParams,
    LearningFramesParams,
    LearningFramesResult,
    LearningMutationResult,
    LearningNodeParams,
)


class LearningCommand(StrEnum):
    DELETE = "learning.delete"
    DETAIL = "learning.detail"
    EDIT = "learning.edit"
    FRAMES = "learning.frames"


class LearningApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def delete(
        self, *, id: str | None | MISSING = MISSING, timeout: float = 30
    ) -> LearningMutationResult:
        """Archive a skill (restorable via curator) or remove a memory chunk."""
        rpc_reply = await self._executor.execute(
            method=LearningCommand.DELETE,
            params=LearningNodeParams.from_fields(id=id),
            timeout=timeout,
        )
        return decode_result(LearningMutationResult, rpc_reply)

    async def detail(
        self, *, id: str | None | MISSING = MISSING, timeout: float = 30
    ) -> LearningDetailResult:
        """Node content (SKILL.md or memory chunk) for an edit prefill."""
        rpc_reply = await self._executor.execute(
            method=LearningCommand.DETAIL,
            params=LearningNodeParams.from_fields(id=id),
            timeout=timeout,
        )
        return decode_result(LearningDetailResult, rpc_reply)

    async def edit(
        self,
        *,
        id: str | None | MISSING = MISSING,
        content: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> LearningMutationResult:
        """Rewrite a node's content (SKILL.md or memory chunk)."""
        rpc_reply = await self._executor.execute(
            method=LearningCommand.EDIT,
            params=LearningEditParams.from_fields(id=id, content=content),
            timeout=timeout,
        )
        return decode_result(LearningMutationResult, rpc_reply)

    async def frames(
        self,
        *,
        cols: int | None | MISSING = MISSING,
        rows: int | None | MISSING = MISSING,
        frames: int | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> LearningFramesResult:
        """Pre-render the /journey timeline (frames + legend/summary) so the TUI
        walks it locally."""
        rpc_reply = await self._executor.execute(
            method=LearningCommand.FRAMES,
            params=LearningFramesParams.from_fields(
                cols=cols, rows=rows, frames=frames
            ),
            timeout=timeout,
        )
        return decode_result(LearningFramesResult, rpc_reply)
