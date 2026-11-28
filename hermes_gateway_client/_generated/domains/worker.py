# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    WorkerExecution,
    WorkerPersistParams,
    WorkerPersistResult,
    WorkerRegisterParams,
    WorkerScopeParams,
)
from hermes_gateway_client.rpc import RpcNamespace


class WorkerAPI(RpcNamespace):
    async def adopt(
        self, params: WorkerScopeParams, *, timeout: float = 30
    ) -> WorkerExecution:
        """Adopt a registered execution after verifying the live producer claim."""
        return await self._call(
            "worker.adopt", params, WorkerExecution, timeout=timeout
        )

    async def persist(
        self, params: WorkerPersistParams, *, timeout: float = 30
    ) -> WorkerPersistResult:
        """Sequence-fenced typed persistence write from an adopted worker."""
        return await self._call(
            "worker.persist", params, WorkerPersistResult, timeout=timeout
        )

    async def register(
        self, params: WorkerRegisterParams, *, timeout: float = 30
    ) -> WorkerExecution:
        """Register a compute worker execution on an idle session."""
        return await self._call(
            "worker.register", params, WorkerExecution, timeout=timeout
        )
