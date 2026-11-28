# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import ProfileParams, UsageModel
from hermes_gateway_client.rpc import RpcExecutor, decode_result


class UsageCommand(StrEnum):
    BARS = "usage.bars"


class UsageApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def bars(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> UsageModel:
        """Two-bar dollar usage view shared by /usage, /topup and /subscription;
        fail-open to unavailable."""
        rpc_reply = await self._executor.execute(
            method=UsageCommand.BARS,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(UsageModel, rpc_reply)
