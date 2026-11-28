# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import MachineFactsResult, Params
from hermes_gateway_client.rpc import RpcNamespace


class MachineAPI(RpcNamespace):
    async def facts(
        self, params: Params | None = None, *, timeout: float = 30
    ) -> MachineFactsResult:
        """Facts about the machine running this backend and its OS account, for the
        desktop first run."""
        return await self._call(
            "machine.facts", params, MachineFactsResult, timeout=timeout
        )
