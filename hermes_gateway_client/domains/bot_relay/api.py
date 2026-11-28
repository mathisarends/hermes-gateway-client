# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import OkResult
from hermes_gateway_client.rpc import RpcNamespace

from .models import (
    BotRelayDeliverParams,
    BotRelayDeliverResult,
    BotRelayOutboxDrainParams,
    BotRelayOutboxDrainResult,
    BotRelayReplyParams,
    BotRelayRosterSyncParams,
    BotRelayRosterSyncResult,
    CanonicalBotCancelParams,
    CanonicalBotCancelResult,
    CanonicalBotDeliverParams,
)


class BotRelayApi(RpcNamespace):
    async def cancel(
        self, params: CanonicalBotCancelParams, *, timeout: float = 30
    ) -> CanonicalBotCancelResult:
        return await self._call(
            "bot_relay.cancel", params, CanonicalBotCancelResult, timeout=timeout
        )

    async def deliver(
        self,
        params: BotRelayDeliverParams | CanonicalBotDeliverParams,
        *,
        timeout: float = 30,
    ) -> BotRelayDeliverResult:
        """Forward an identified DM to the target profile's authority and return
        its delivery receipt."""
        return await self._call(
            "bot_relay.deliver", params, BotRelayDeliverResult, timeout=timeout
        )

    async def outbox_drain(
        self, params: BotRelayOutboxDrainParams | None = None, *, timeout: float = 30
    ) -> BotRelayOutboxDrainResult:
        """Atomically claim every pending cross-connection envelope queued on this
        gateway."""
        return await self._call(
            "bot_relay.outbox.drain", params, BotRelayOutboxDrainResult, timeout=timeout
        )

    async def reply(
        self, params: BotRelayReplyParams, *, timeout: float = 30
    ) -> OkResult:
        """Write a relayed reply and/or typed error for an envelope so the sender-
        side waiter resolves."""
        return await self._call("bot_relay.reply", params, OkResult, timeout=timeout)

    async def roster_sync(
        self, params: BotRelayRosterSyncParams | None = None, *, timeout: float = 30
    ) -> BotRelayRosterSyncResult:
        """Replace this gateway's view of agents on other connections; answers the
        accepted row count."""
        return await self._call(
            "bot_relay.roster.sync", params, BotRelayRosterSyncResult, timeout=timeout
        )

    async def settle(
        self, params: CanonicalBotDeliverParams, *, timeout: float = 30
    ) -> BotRelayDeliverResult:
        return await self._call(
            "bot_relay.settle", params, BotRelayDeliverResult, timeout=timeout
        )
