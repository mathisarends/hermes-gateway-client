# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import (
    FieldSessionScoped,
    ToolsetsListResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class ToolsetsApi(RpcNamespace):
    async def list(
        self, params: FieldSessionScoped | None = None, *, timeout: float = 30
    ) -> ToolsetsListResult:
        """Toolset summaries (no tool names) for the desktop Toolsets tab."""
        return await self._call(
            "toolsets.list", params, ToolsetsListResult, timeout=timeout
        )
