# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import GatewayCapabilitiesResult, PingParams


class GatewayCommand(StrEnum):
    CAPABILITIES = "gateway.capabilities"


class GatewayApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def capabilities(self, *, timeout: float = 30) -> GatewayCapabilitiesResult:
        """What THIS build enforces (a client withholds a feature unless
        advertised)."""
        params = PingParams()
        rpc_reply = await self._executor.execute(
            method=GatewayCommand.CAPABILITIES, params=params, timeout=timeout
        )
        return decode_result(GatewayCapabilitiesResult, rpc_reply)
