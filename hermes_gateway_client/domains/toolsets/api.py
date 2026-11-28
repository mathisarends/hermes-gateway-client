# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import (
    FieldSessionScoped,
    ToolsetsListResult,
)
from hermes_gateway_client.rpc import RpcExecutor, decode_result


class ToolsetsCommand(StrEnum):
    LIST = "toolsets.list"


class ToolsetsApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def list(
        self, *, session_id: str | None | MISSING = MISSING, timeout: float = 30
    ) -> ToolsetsListResult:
        """Toolset summaries (no tool names) for the desktop Toolsets tab."""
        rpc_reply = await self._executor.execute(
            method=ToolsetsCommand.LIST,
            params=FieldSessionScoped.from_fields(session_id=session_id),
            timeout=timeout,
        )
        return decode_result(ToolsetsListResult, rpc_reply)
