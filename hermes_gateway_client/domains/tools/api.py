# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import (
    FieldSessionScoped,
    ToolsetsListResult,
)
from hermes_gateway_client.rpc import RpcNamespace

from .models import ToolsConfigureParams, ToolsConfigureResult, ToolsShowResult


class ToolsApi(RpcNamespace):
    async def configure(
        self, params: ToolsConfigureParams, *, timeout: float = 30
    ) -> ToolsConfigureResult:
        """Persist a toolset / MCP enable-disable change and rebuild the session
        agent so it takes effect now."""
        return await self._call(
            "tools.configure", params, ToolsConfigureResult, timeout=timeout
        )

    async def list(
        self, params: FieldSessionScoped | None = None, *, timeout: float = 30
    ) -> ToolsetsListResult:
        """Every toolset with its resolved tool names, flagged against the
        session's (or config's) enabled set."""
        return await self._call(
            "tools.list", params, ToolsetsListResult, timeout=timeout
        )

    async def show(
        self, params: FieldSessionScoped | None = None, *, timeout: float = 30
    ) -> ToolsShowResult:
        """The /tools listing grouped by toolset, including tools deferred behind
        the tool_search bridge."""
        return await self._call("tools.show", params, ToolsShowResult, timeout=timeout)
