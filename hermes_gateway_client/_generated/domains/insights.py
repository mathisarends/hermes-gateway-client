# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import InsightsGetParams, InsightsGetResult
from hermes_gateway_client.rpc import RpcNamespace


class InsightsAPI(RpcNamespace):
    async def get(
        self, params: InsightsGetParams | None = None, *, timeout: float = 30
    ) -> InsightsGetResult:
        """Session/message counts over the last ``days`` for the (optionally
        scoped) profile store."""
        return await self._call(
            "insights.get", params, InsightsGetResult, timeout=timeout
        )
