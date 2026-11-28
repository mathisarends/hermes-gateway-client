# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    ConnectionRespondParams,
    ConnectionRespondResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class ConnectionAPI(RpcNamespace):
    async def respond(
        self, params: ConnectionRespondParams, *, timeout: float = 30
    ) -> ConnectionRespondResult:
        """Per-target outcomes from the card, and an optional Continue."""
        return await self._call(
            "connection.respond", params, ConnectionRespondResult, timeout=timeout
        )
