# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import DelegationPauseParams, DelegationPauseResult, DelegationStatusResult


class DelegationCommand(StrEnum):
    PAUSE = "delegation.pause"
    STATUS = "delegation.status"


class DelegationApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def pause(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        paused: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> DelegationPauseResult:
        """Block/unblock NEW spawns globally (active children keep running);
        returns the new state."""
        rpc_reply = await self._executor.execute(
            method=DelegationCommand.PAUSE,
            params=DelegationPauseParams.from_fields(profile=profile, paused=paused),
            timeout=timeout,
        )
        return decode_result(DelegationPauseResult, rpc_reply)

    async def status(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> DelegationStatusResult:
        """Running subagent tree plus the spawn pause flag and limits."""
        rpc_reply = await self._executor.execute(
            method=DelegationCommand.STATUS,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(DelegationStatusResult, rpc_reply)
