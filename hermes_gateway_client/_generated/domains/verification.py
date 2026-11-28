# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    VerificationStatusParams,
    VerificationStatusResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class VerificationAPI(RpcNamespace):
    async def status(
        self, params: VerificationStatusParams | None = None, *, timeout: float = 30
    ) -> VerificationStatusResult:
        """Best known verification evidence for a cwd/session; read-only, never
        runs checks."""
        return await self._call(
            "verification.status", params, VerificationStatusResult, timeout=timeout
        )
