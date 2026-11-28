# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class SubscriptionAPI(Namespace):
    async def change(
        self, params: models.SubscriptionChangeParams, *, timeout: float = 30
    ) -> models.BillingPendingChangeResult:
        return cast(
            models.BillingPendingChangeResult,
            await self._invoke("subscription.change", params, timeout),
        )

    async def preview(
        self, params: models.SubscriptionPreviewParams, *, timeout: float = 30
    ) -> models.SubscriptionPreviewResult:
        return cast(
            models.SubscriptionPreviewResult,
            await self._invoke("subscription.preview", params, timeout),
        )

    async def resume(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.BillingPendingChangeResult:
        return cast(
            models.BillingPendingChangeResult,
            await self._invoke("subscription.resume", params, timeout),
        )

    async def state(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.SubscriptionStateResult:
        return cast(
            models.SubscriptionStateResult,
            await self._invoke("subscription.state", params, timeout),
        )

    async def upgrade(
        self, params: models.SubscriptionUpgradeParams, *, timeout: float = 30
    ) -> models.SubscriptionUpgradeResult:
        return cast(
            models.SubscriptionUpgradeResult,
            await self._invoke("subscription.upgrade", params, timeout),
        )
