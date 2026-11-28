# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    BillingPendingChangeResult,
    SubscriptionChangeParams,
    SubscriptionPreviewParams,
    SubscriptionPreviewResult,
    SubscriptionStateResult,
    SubscriptionUpgradeParams,
    SubscriptionUpgradeResult,
)


class SubscriptionCommand(StrEnum):
    CHANGE = "subscription.change"
    PREVIEW = "subscription.preview"
    RESUME = "subscription.resume"
    STATE = "subscription.state"
    UPGRADE = "subscription.upgrade"


class SubscriptionApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def change(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        subscription_type_id: str | None | MISSING = MISSING,
        cancel: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> BillingPendingChangeResult:
        """Schedule a downgrade / same-price change or a period-end cancellation."""
        rpc_reply = await self._executor.execute(
            method=SubscriptionCommand.CHANGE,
            params=SubscriptionChangeParams.from_fields(
                profile=profile,
                subscription_type_id=subscription_type_id,
                cancel=cancel,
            ),
            timeout=timeout,
        )
        return decode_result(BillingPendingChangeResult, rpc_reply)

    async def preview(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        subscription_type_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SubscriptionPreviewResult:
        """Chargeless quote of what a plan change would do (billing:manage)."""
        rpc_reply = await self._executor.execute(
            method=SubscriptionCommand.PREVIEW,
            params=SubscriptionPreviewParams.from_fields(
                profile=profile, subscription_type_id=subscription_type_id
            ),
            timeout=timeout,
        )
        return decode_result(SubscriptionPreviewResult, rpc_reply)

    async def resume(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> BillingPendingChangeResult:
        """Clear a scheduled downgrade / cancellation (re-enables recurring spend)."""
        rpc_reply = await self._executor.execute(
            method=SubscriptionCommand.RESUME,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(BillingPendingChangeResult, rpc_reply)

    async def state(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> SubscriptionStateResult:
        """Current plan, tier catalog and usage for the picker; fail-open when
        logged out."""
        rpc_reply = await self._executor.execute(
            method=SubscriptionCommand.STATE,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(SubscriptionStateResult, rpc_reply)

    async def upgrade(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        subscription_type_id: str | None | MISSING = MISSING,
        idempotency_key: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SubscriptionUpgradeResult:
        """Prorate, charge and flip the plan (billing:manage, idempotent)."""
        rpc_reply = await self._executor.execute(
            method=SubscriptionCommand.UPGRADE,
            params=SubscriptionUpgradeParams.from_fields(
                profile=profile,
                subscription_type_id=subscription_type_id,
                idempotency_key=idempotency_key,
            ),
            timeout=timeout,
        )
        return decode_result(SubscriptionUpgradeResult, rpc_reply)
