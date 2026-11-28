# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import MachineFactsResult, Params


class MachineCommand(StrEnum):
    FACTS = "machine.facts"


class MachineApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def facts(self, *, timeout: float = 30) -> MachineFactsResult:
        """Facts about the machine running this backend and its OS account, for the
        desktop first run."""
        params = Params()
        rpc_reply = await self._executor.execute(
            method=MachineCommand.FACTS, params=params, timeout=timeout
        )
        return decode_result(MachineFactsResult, rpc_reply)
