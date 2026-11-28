# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.rpc import RpcNamespace

from .models import MessageReactParams, MessageReactResult


class MessageApi(RpcNamespace):
    async def react(
        self, params: MessageReactParams, *, timeout: float = 30
    ) -> MessageReactResult:
        """Set/clear one author's emoji reaction on a message; returns the row's
        full reaction list."""
        return await self._call(
            "message.react", params, MessageReactResult, timeout=timeout
        )
