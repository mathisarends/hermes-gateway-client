# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import A2aForwardParams, A2aForwardResult
from hermes_gateway_client.rpc import RpcNamespace


class A2aAPI(RpcNamespace):
    async def forward(
        self, params: A2aForwardParams, *, timeout: float = 30
    ) -> A2aForwardResult:
        """Forward one A2A input into the conversation its identity tuple names."""
        return await self._call(
            "a2a.forward", params, A2aForwardResult, timeout=timeout
        )
