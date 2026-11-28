# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import RuntimeDescribeParams, RuntimeDescribeResult
from hermes_gateway_client.rpc import RpcNamespace


class RuntimeAPI(RpcNamespace):
    async def describe(
        self, params: RuntimeDescribeParams | None = None, *, timeout: float = 30
    ) -> RuntimeDescribeResult:
        """Owner identity and the canonical capabilities a client may rely on."""
        return await self._call(
            "runtime.describe", params, RuntimeDescribeResult, timeout=timeout
        )
