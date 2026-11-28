# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcNamespace

from .models import SetupRuntimeCheckParams, SetupRuntimeCheckResult, SetupStatusResult


class SetupApi(RpcNamespace):
    async def runtime_check(
        self, params: SetupRuntimeCheckParams | None = None, *, timeout: float = 30
    ) -> SetupRuntimeCheckResult:
        """Strict provider check through the same runtime resolution the agent uses
        on session creation."""
        return await self._call(
            "setup.runtime_check", params, SetupRuntimeCheckResult, timeout=timeout
        )

    async def status(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> SetupStatusResult:
        """Loose provider check: is ANY provider auth state discoverable for the
        (launch or named) profile."""
        return await self._call(
            "setup.status", params, SetupStatusResult, timeout=timeout
        )
