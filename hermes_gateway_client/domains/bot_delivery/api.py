# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import BotDeliveryListParams, BotDeliveryListResult


class BotDeliveryCommand(StrEnum):
    LIST = "bot_delivery.list"


class BotDeliveryApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def list(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> BotDeliveryListResult:
        """Read-only: this bot's unsettled message_agent deliveries to local
        teammates, newest first."""
        rpc_reply = await self._executor.execute(
            method=BotDeliveryCommand.LIST,
            params=BotDeliveryListParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(BotDeliveryListResult, rpc_reply)
