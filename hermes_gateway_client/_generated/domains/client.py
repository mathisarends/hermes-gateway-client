# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    ClientActivityParams,
    ClientCapabilitiesParams,
    ClientCapabilitiesResult,
    EmptyResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class ClientAPI(RpcNamespace):
    async def activity(
        self, params: ClientActivityParams, *, timeout: float = 30
    ) -> EmptyResult:
        """Whether the user is at this client, sent only when
        ``client.capabilities`` answered ``client_activity: true``; each report
        replaces the connection's last one, is kept in memory per connection and
        session, and grants nothing."""
        return await self._call("client.activity", params, EmptyResult, timeout=timeout)

    async def capabilities(
        self, params: ClientCapabilitiesParams | None = None, *, timeout: float = 30
    ) -> ClientCapabilitiesResult:
        """What the calling client handles, sent once per connection (after
        gateway.ready); returns the server→client request methods this backend
        may send."""
        return await self._call(
            "client.capabilities", params, ClientCapabilitiesResult, timeout=timeout
        )
