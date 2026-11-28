# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import AgentsListParams, AgentsListResult
from hermes_gateway_client.rpc import RpcNamespace


class AgentsAPI(RpcNamespace):
    async def list(
        self, params: AgentsListParams | None = None, *, timeout: float = 30
    ) -> AgentsListResult:
        """Registry-wide background process summary for ``/agents``."""
        return await self._call(
            "agents.list", params, AgentsListResult, timeout=timeout
        )
