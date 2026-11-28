# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import RuntimeDescribeParams, RuntimeDescribeResult


class RuntimeCommand(StrEnum):
    DESCRIBE = "runtime.describe"


class RuntimeApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def describe(self, *, timeout: float = 30) -> RuntimeDescribeResult:
        """Owner identity and the canonical capabilities a client may rely on."""
        rpc_reply = await self._executor.execute(
            method=RuntimeCommand.DESCRIBE,
            params=RuntimeDescribeParams(),
            timeout=timeout,
        )
        return decode_result(RuntimeDescribeResult, rpc_reply)
