# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import AccountOwner, SessionOwner
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import ConnectionAnswer, ConnectionRespondParams, ConnectionRespondResult


class ConnectionCommand(StrEnum):
    RESPOND = "connection.respond"


class ConnectionApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def respond(
        self,
        *,
        owner: SessionOwner | AccountOwner,
        op_id: str,
        result: ConnectionAnswer,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ConnectionRespondResult:
        """Per-target outcomes from the card, and an optional Continue."""
        rpc_reply = await self._executor.execute(
            method=ConnectionCommand.RESPOND,
            params=ConnectionRespondParams.from_fields(
                owner=owner, op_id=op_id, result=result, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(ConnectionRespondResult, rpc_reply)
