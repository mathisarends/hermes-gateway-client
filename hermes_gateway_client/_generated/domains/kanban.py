# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import KanbanRunParams, KanbanRunResult
from hermes_gateway_client.rpc import RpcNamespace


class KanbanAPI(RpcNamespace):
    async def run(
        self, params: KanbanRunParams, *, timeout: float = 30
    ) -> KanbanRunResult:
        """Native-owner only: admit the dispatcher's current claim on a kanban
        task."""
        return await self._call("kanban.run", params, KanbanRunResult, timeout=timeout)
