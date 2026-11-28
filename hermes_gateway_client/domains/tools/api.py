# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

import builtins
from enum import StrEnum
from typing import Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import (
    FieldSessionScoped,
    ToolsetsListResult,
)
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import ToolsConfigureParams, ToolsConfigureResult, ToolsShowResult


class ToolsCommand(StrEnum):
    CONFIGURE = "tools.configure"
    LIST = "tools.list"
    SHOW = "tools.show"


class ToolsApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def configure(
        self,
        *,
        action: Literal["enable", "disable"],
        names: builtins.list[str],
        session_id: str | None | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ToolsConfigureResult:
        """Persist a toolset / MCP enable-disable change and rebuild the session
        agent so it takes effect now."""
        rpc_reply = await self._executor.execute(
            method=ToolsCommand.CONFIGURE,
            params=ToolsConfigureParams.from_fields(
                action=action, names=names, session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(ToolsConfigureResult, rpc_reply)

    async def list(
        self, *, session_id: str | None | MISSING = MISSING, timeout: float = 30
    ) -> ToolsetsListResult:
        """Every toolset with its resolved tool names, flagged against the
        session's (or config's) enabled set."""
        rpc_reply = await self._executor.execute(
            method=ToolsCommand.LIST,
            params=FieldSessionScoped.from_fields(session_id=session_id),
            timeout=timeout,
        )
        return decode_result(ToolsetsListResult, rpc_reply)

    async def show(
        self, *, session_id: str | None | MISSING = MISSING, timeout: float = 30
    ) -> ToolsShowResult:
        """The /tools listing grouped by toolset, including tools deferred behind
        the tool_search bridge."""
        rpc_reply = await self._executor.execute(
            method=ToolsCommand.SHOW,
            params=FieldSessionScoped.from_fields(session_id=session_id),
            timeout=timeout,
        )
        return decode_result(ToolsShowResult, rpc_reply)
