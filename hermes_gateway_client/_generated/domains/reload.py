# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    ReloadEnvParams,
    ReloadEnvResult,
    ReloadMcpParams,
    ReloadMcpResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class ReloadAPI(RpcNamespace):
    async def env(
        self, params: ReloadEnvParams | None = None, *, timeout: float = 30
    ) -> ReloadEnvResult:
        """Re-read ~/.hermes/.env (CLI /reload parity); built agents keep their
        pool until /new."""
        return await self._call("reload.env", params, ReloadEnvResult, timeout=timeout)

    async def mcp(
        self, params: ReloadMcpParams | None = None, *, timeout: float = 30
    ) -> ReloadMcpResult:
        """Tear down and rediscover MCP servers for every live session (prompt
        cache is invalidated)."""
        return await self._call("reload.mcp", params, ReloadMcpResult, timeout=timeout)
