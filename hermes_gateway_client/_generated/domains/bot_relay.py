# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class BotRelayAPI(Namespace):
    async def cancel(
        self, params: models.CanonicalBotCancelParams, *, timeout: float = 30
    ) -> models.CanonicalBotCancelResult:
        return cast(
            models.CanonicalBotCancelResult,
            await self._invoke("bot_relay.cancel", params, timeout),
        )

    async def deliver(
        self,
        params: models.BotRelayDeliverParams | models.CanonicalBotDeliverParams,
        *,
        timeout: float = 30,
    ) -> models.BotRelayDeliverResult:
        return cast(
            models.BotRelayDeliverResult,
            await self._invoke("bot_relay.deliver", params, timeout),
        )

    async def outbox_drain(
        self, params: models.BotRelayOutboxDrainParams, *, timeout: float = 30
    ) -> models.BotRelayOutboxDrainResult:
        return cast(
            models.BotRelayOutboxDrainResult,
            await self._invoke("bot_relay.outbox.drain", params, timeout),
        )

    async def reply(
        self, params: models.BotRelayReplyParams, *, timeout: float = 30
    ) -> models.OkResult:
        return cast(
            models.OkResult, await self._invoke("bot_relay.reply", params, timeout)
        )

    async def roster_sync(
        self, params: models.BotRelayRosterSyncParams, *, timeout: float = 30
    ) -> models.BotRelayRosterSyncResult:
        return cast(
            models.BotRelayRosterSyncResult,
            await self._invoke("bot_relay.roster.sync", params, timeout),
        )

    async def settle(
        self, params: models.CanonicalBotDeliverParams, *, timeout: float = 30
    ) -> models.BotRelayDeliverResult:
        return cast(
            models.BotRelayDeliverResult,
            await self._invoke("bot_relay.settle", params, timeout),
        )
