# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcNamespace

from .models import DelegationPauseParams, DelegationPauseResult, DelegationStatusResult


class DelegationApi(RpcNamespace):
    async def pause(
        self, params: DelegationPauseParams | None = None, *, timeout: float = 30
    ) -> DelegationPauseResult:
        """Block/unblock NEW spawns globally (active children keep running);
        returns the new state."""
        return await self._call(
            "delegation.pause", params, DelegationPauseResult, timeout=timeout
        )

    async def status(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> DelegationStatusResult:
        """Running subagent tree plus the spawn pause flag and limits."""
        return await self._call(
            "delegation.status", params, DelegationStatusResult, timeout=timeout
        )
