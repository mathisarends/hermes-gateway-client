# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import CanonicalClientIdentity
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    ClientActivityParams,
    ClientCapabilitiesParams,
    ClientCapabilitiesResult,
    EmptyResult,
    Session,
)


class ClientCommand(StrEnum):
    ACTIVITY = "client.activity"
    CAPABILITIES = "client.capabilities"


class ClientApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def activity(
        self,
        *,
        sessions: list[Session],
        idle_seconds: float,
        basis: Literal["system", "page"],
        can_alert: bool | MISSING = MISSING,
        away: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> EmptyResult:
        """Whether the user is at this client, sent only when
        ``client.capabilities`` answered ``client_activity: true``; each report
        replaces the connection's last one, is kept in memory per connection and
        session, and grants nothing."""
        rpc_reply = await self._executor.execute(
            method=ClientCommand.ACTIVITY,
            params=ClientActivityParams.from_fields(
                sessions=sessions,
                idle_seconds=idle_seconds,
                basis=basis,
                can_alert=can_alert,
                away=away,
            ),
            timeout=timeout,
        )
        return decode_result(EmptyResult, rpc_reply)

    async def capabilities(
        self,
        *,
        server_requests: bool | MISSING = MISSING,
        desktop_local: bool | MISSING = MISSING,
        client: CanonicalClientIdentity | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ClientCapabilitiesResult:
        """What the calling client handles, sent once per connection (after
        gateway.ready); returns the server→client request methods this backend
        may send."""
        rpc_reply = await self._executor.execute(
            method=ClientCommand.CAPABILITIES,
            params=ClientCapabilitiesParams.from_fields(
                server_requests=server_requests,
                desktop_local=desktop_local,
                client=client,
            ),
            timeout=timeout,
        )
        return decode_result(ClientCapabilitiesResult, rpc_reply)
