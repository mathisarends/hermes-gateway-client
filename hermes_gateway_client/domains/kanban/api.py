# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import KanbanRunParams, KanbanRunResult


class KanbanCommand(StrEnum):
    RUN = "kanban.run"


class KanbanApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def run(
        self,
        *,
        board: str,
        task_id: str,
        run_id: int,
        claim_lock: str,
        db: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> KanbanRunResult:
        """Native-owner only: admit the dispatcher's current claim on a kanban
        task."""
        rpc_reply = await self._executor.execute(
            method=KanbanCommand.RUN,
            params=KanbanRunParams.from_fields(
                board=board,
                task_id=task_id,
                run_id=run_id,
                claim_lock=claim_lock,
                db=db,
            ),
            timeout=timeout,
        )
        return decode_result(KanbanRunResult, rpc_reply)
