# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Any

from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    WorkerExecution,
    WorkerPersistParams,
    WorkerPersistResult,
    WorkerRegisterParams,
    WorkerScopeParams,
)


class WorkerCommand(StrEnum):
    ADOPT = "worker.adopt"
    PERSIST = "worker.persist"
    REGISTER = "worker.register"


class WorkerApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def adopt(
        self,
        *,
        profile_id: str,
        session_id: str,
        execution_id: str,
        generation: int,
        pid: int,
        birth: float,
        secret: str,
        timeout: float = 30,
    ) -> WorkerExecution:
        """Adopt a registered execution after verifying the live producer claim."""
        rpc_reply = await self._executor.execute(
            method=WorkerCommand.ADOPT,
            params=WorkerScopeParams.from_fields(
                profile_id=profile_id,
                session_id=session_id,
                execution_id=execution_id,
                generation=generation,
                pid=pid,
                birth=birth,
                secret=secret,
            ),
            timeout=timeout,
        )
        return decode_result(WorkerExecution, rpc_reply)

    async def persist(
        self,
        *,
        profile_id: str,
        session_id: str,
        execution_id: str,
        generation: int,
        pid: int,
        birth: float,
        secret: str,
        epoch: int,
        sequence: int,
        operation: str,
        payload: dict[str, Any],
        timeout: float = 30,
    ) -> WorkerPersistResult:
        """Sequence-fenced typed persistence write from an adopted worker."""
        rpc_reply = await self._executor.execute(
            method=WorkerCommand.PERSIST,
            params=WorkerPersistParams.from_fields(
                profile_id=profile_id,
                session_id=session_id,
                execution_id=execution_id,
                generation=generation,
                pid=pid,
                birth=birth,
                secret=secret,
                epoch=epoch,
                sequence=sequence,
                operation=operation,
                payload=payload,
            ),
            timeout=timeout,
        )
        return decode_result(WorkerPersistResult, rpc_reply)

    async def register(
        self,
        *,
        profile_id: str,
        session_id: str,
        execution_id: str,
        generation: int,
        pid: int,
        birth: float,
        secret: str,
        kind: str,
        timeout: float = 30,
    ) -> WorkerExecution:
        """Register a compute worker execution on an idle session."""
        rpc_reply = await self._executor.execute(
            method=WorkerCommand.REGISTER,
            params=WorkerRegisterParams.from_fields(
                profile_id=profile_id,
                session_id=session_id,
                execution_id=execution_id,
                generation=generation,
                pid=pid,
                birth=birth,
                secret=secret,
                kind=kind,
            ),
            timeout=timeout,
        )
        return decode_result(WorkerExecution, rpc_reply)
