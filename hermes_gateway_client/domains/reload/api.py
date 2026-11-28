# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import ReloadEnvParams, ReloadEnvResult, ReloadMcpParams, ReloadMcpResult


class ReloadCommand(StrEnum):
    ENV = "reload.env"
    MCP = "reload.mcp"


class ReloadApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def env(
        self,
        *,
        session_id: str | None | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ReloadEnvResult:
        """Re-read ~/.hermes/.env (CLI /reload parity); built agents keep their
        pool until /new."""
        rpc_reply = await self._executor.execute(
            method=ReloadCommand.ENV,
            params=ReloadEnvParams.from_fields(session_id=session_id, profile=profile),
            timeout=timeout,
        )
        return decode_result(ReloadEnvResult, rpc_reply)

    async def mcp(
        self,
        *,
        session_id: str | None | MISSING = MISSING,
        confirm: bool | MISSING = MISSING,
        always: bool | MISSING = MISSING,
        rev: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ReloadMcpResult:
        """Tear down and rediscover MCP servers for every live session (prompt
        cache is invalidated)."""
        rpc_reply = await self._executor.execute(
            method=ReloadCommand.MCP,
            params=ReloadMcpParams.from_fields(
                session_id=session_id, confirm=confirm, always=always, rev=rev
            ),
            timeout=timeout,
        )
        return decode_result(ReloadMcpResult, rpc_reply)
