# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import SetupRuntimeCheckParams, SetupRuntimeCheckResult, SetupStatusResult


class SetupCommand(StrEnum):
    RUNTIME_CHECK = "setup.runtime_check"
    STATUS = "setup.status"


class SetupApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def runtime_check(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        provider: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SetupRuntimeCheckResult:
        """Strict provider check through the same runtime resolution the agent uses
        on session creation."""
        rpc_reply = await self._executor.execute(
            method=SetupCommand.RUNTIME_CHECK,
            params=SetupRuntimeCheckParams.from_fields(
                profile=profile, provider=provider
            ),
            timeout=timeout,
        )
        return decode_result(SetupRuntimeCheckResult, rpc_reply)

    async def status(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> SetupStatusResult:
        """Loose provider check: is ANY provider auth state discoverable for the
        (launch or named) profile."""
        rpc_reply = await self._executor.execute(
            method=SetupCommand.STATUS,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(SetupStatusResult, rpc_reply)
