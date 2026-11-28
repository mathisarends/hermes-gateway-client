# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Any

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import OkResult
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    BotRelayDeliverResult,
    BotRelayOutboxDrainParams,
    BotRelayOutboxDrainResult,
    BotRelayReplyParams,
    BotRelayRosterSyncParams,
    BotRelayRosterSyncResult,
    CanonicalBotCancelParams,
    CanonicalBotCancelResult,
    CanonicalBotDeliverParams,
    RelayAgentRow,
)


class BotRelayCommand(StrEnum):
    CANCEL = "bot_relay.cancel"
    DELIVER = "bot_relay.deliver"
    OUTBOX_DRAIN = "bot_relay.outbox.drain"
    REPLY = "bot_relay.reply"
    ROSTER_SYNC = "bot_relay.roster.sync"
    SETTLE = "bot_relay.settle"


class BotRelayApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def cancel(
        self,
        *,
        id: str,
        profile: str | None | MISSING = MISSING,
        author_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> CanonicalBotCancelResult:
        rpc_reply = await self._executor.execute(
            method=BotRelayCommand.CANCEL,
            params=CanonicalBotCancelParams.from_fields(
                id=id, profile=profile, author_id=author_id
            ),
            timeout=timeout,
        )
        return decode_result(CanonicalBotCancelResult, rpc_reply)

    async def deliver(
        self,
        *,
        id: str,
        message: str,
        profile: str | None | MISSING = MISSING,
        from_profile: str | None | MISSING = MISSING,
        from_handle: str | None | MISSING = MISSING,
        from_connection: str | None | MISSING = MISSING,
        session_id: str | None | MISSING = MISSING,
        author: dict[str, Any] | None | MISSING = MISSING,
        notification_category: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> BotRelayDeliverResult:
        """Forward an identified DM to the target profile's authority and return
        its delivery receipt."""
        params_type = self._executor.params_type(BotRelayCommand.DELIVER)
        rpc_reply = await self._executor.execute(
            method=BotRelayCommand.DELIVER,
            params=params_type.from_fields(
                id=id,
                message=message,
                profile=profile,
                from_profile=from_profile,
                from_handle=from_handle,
                from_connection=from_connection,
                session_id=session_id,
                author=author,
                notification_category=notification_category,
            ),
            timeout=timeout,
        )
        return decode_result(BotRelayDeliverResult, rpc_reply)

    async def outbox_drain(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> BotRelayOutboxDrainResult:
        """Atomically claim every pending cross-connection envelope queued on this
        gateway."""
        rpc_reply = await self._executor.execute(
            method=BotRelayCommand.OUTBOX_DRAIN,
            params=BotRelayOutboxDrainParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(BotRelayOutboxDrainResult, rpc_reply)

    async def reply(
        self,
        *,
        id: str,
        profile: str | None | MISSING = MISSING,
        reply: str | None | MISSING = MISSING,
        error: str | None | MISSING = MISSING,
        reason: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> OkResult:
        """Write a relayed reply and/or typed error for an envelope so the sender-
        side waiter resolves."""
        rpc_reply = await self._executor.execute(
            method=BotRelayCommand.REPLY,
            params=BotRelayReplyParams.from_fields(
                id=id, profile=profile, reply=reply, error=error, reason=reason
            ),
            timeout=timeout,
        )
        return decode_result(OkResult, rpc_reply)

    async def roster_sync(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        agents: list[RelayAgentRow] | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> BotRelayRosterSyncResult:
        """Replace this gateway's view of agents on other connections; answers the
        accepted row count."""
        rpc_reply = await self._executor.execute(
            method=BotRelayCommand.ROSTER_SYNC,
            params=BotRelayRosterSyncParams.from_fields(profile=profile, agents=agents),
            timeout=timeout,
        )
        return decode_result(BotRelayRosterSyncResult, rpc_reply)

    async def settle(
        self,
        *,
        message: str,
        id: str,
        profile: str | None | MISSING = MISSING,
        session_id: str | None | MISSING = MISSING,
        author: dict[str, Any] | None | MISSING = MISSING,
        notification_category: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> BotRelayDeliverResult:
        rpc_reply = await self._executor.execute(
            method=BotRelayCommand.SETTLE,
            params=CanonicalBotDeliverParams.from_fields(
                message=message,
                id=id,
                profile=profile,
                session_id=session_id,
                author=author,
                notification_category=notification_category,
            ),
            timeout=timeout,
        )
        return decode_result(BotRelayDeliverResult, rpc_reply)
