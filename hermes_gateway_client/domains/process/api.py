# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    ProcessKillParams,
    ProcessKillResult,
    ProcessListParams,
    ProcessListResult,
    ProcessStopParams,
    ProcessStopResult,
)


class ProcessCommand(StrEnum):
    KILL = "process.kill"
    LIST = "process.list"
    STOP = "process.stop"


class ProcessApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def kill(
        self,
        *,
        session_id: str,
        process_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProcessKillResult:
        """Kill one background process the caller's session owns and return its
        output snapshot."""
        rpc_reply = await self._executor.execute(
            method=ProcessCommand.KILL,
            params=ProcessKillParams.from_fields(
                session_id=session_id, process_id=process_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(ProcessKillResult, rpc_reply)

    async def list(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProcessListResult:
        """Background processes owned by the caller's session (desktop status stack
        poll)."""
        rpc_reply = await self._executor.execute(
            method=ProcessCommand.LIST,
            params=ProcessListParams.from_fields(
                session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(ProcessListResult, rpc_reply)

    async def stop(
        self,
        *,
        session_id: str | None | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProcessStopResult:
        """``/stop``: on the shared owner, kill the background processes
        ``session_id`` owns (required); a standalone sidecar kills every process
        it holds. Answers the count killed."""
        rpc_reply = await self._executor.execute(
            method=ProcessCommand.STOP,
            params=ProcessStopParams.from_fields(
                session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(ProcessStopResult, rpc_reply)
