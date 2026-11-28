# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import A2aForwardParams, A2aForwardResult


class A2aCommand(StrEnum):
    FORWARD = "a2a.forward"


class A2aApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def forward(
        self,
        *,
        agent: str,
        tenant: str,
        peer: str,
        context_id: str,
        input_id: str,
        text: str,
        timeout: float = 30,
    ) -> A2aForwardResult:
        """Forward one A2A input into the conversation its identity tuple names."""
        rpc_reply = await self._executor.execute(
            method=A2aCommand.FORWARD,
            params=A2aForwardParams.from_fields(
                agent=agent,
                tenant=tenant,
                peer=peer,
                context_id=context_id,
                input_id=input_id,
                text=text,
            ),
            timeout=timeout,
        )
        return decode_result(A2aForwardResult, rpc_reply)
