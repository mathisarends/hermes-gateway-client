# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcNamespace

from .models import (
    BillingPendingChangeResult,
    SubscriptionChangeParams,
    SubscriptionPreviewParams,
    SubscriptionPreviewResult,
    SubscriptionStateResult,
    SubscriptionUpgradeParams,
    SubscriptionUpgradeResult,
)


class SubscriptionApi(RpcNamespace):
    async def change(
        self, params: SubscriptionChangeParams | None = None, *, timeout: float = 30
    ) -> BillingPendingChangeResult:
        """Schedule a downgrade / same-price change or a period-end cancellation."""
        return await self._call(
            "subscription.change", params, BillingPendingChangeResult, timeout=timeout
        )

    async def preview(
        self, params: SubscriptionPreviewParams | None = None, *, timeout: float = 30
    ) -> SubscriptionPreviewResult:
        """Chargeless quote of what a plan change would do (billing:manage)."""
        return await self._call(
            "subscription.preview", params, SubscriptionPreviewResult, timeout=timeout
        )

    async def resume(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> BillingPendingChangeResult:
        """Clear a scheduled downgrade / cancellation (re-enables recurring spend)."""
        return await self._call(
            "subscription.resume", params, BillingPendingChangeResult, timeout=timeout
        )

    async def state(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> SubscriptionStateResult:
        """Current plan, tier catalog and usage for the picker; fail-open when
        logged out."""
        return await self._call(
            "subscription.state", params, SubscriptionStateResult, timeout=timeout
        )

    async def upgrade(
        self, params: SubscriptionUpgradeParams | None = None, *, timeout: float = 30
    ) -> SubscriptionUpgradeResult:
        """Prorate, charge and flip the plan (billing:manage, idempotent)."""
        return await self._call(
            "subscription.upgrade", params, SubscriptionUpgradeResult, timeout=timeout
        )
