# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import BotDeliveryListParams, BotDeliveryListResult
from hermes_gateway_client.rpc import RpcNamespace


class BotDeliveryAPI(RpcNamespace):
    async def list(
        self, params: BotDeliveryListParams | None = None, *, timeout: float = 30
    ) -> BotDeliveryListResult:
        """Read-only: this bot's unsettled message_agent deliveries to local
        teammates, newest first."""
        return await self._call(
            "bot_delivery.list", params, BotDeliveryListResult, timeout=timeout
        )
