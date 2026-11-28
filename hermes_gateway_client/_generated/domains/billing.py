# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class BillingAPI(Namespace):
    async def auto_reload(
        self, params: models.BillingAutoReloadParams, *, timeout: float = 30
    ) -> models.BillingMutationResult:
        return cast(
            models.BillingMutationResult,
            await self._invoke("billing.auto_reload", params, timeout),
        )

    async def charge(
        self, params: models.BillingChargeParams, *, timeout: float = 30
    ) -> models.BillingChargeResult:
        return cast(
            models.BillingChargeResult,
            await self._invoke("billing.charge", params, timeout),
        )

    async def charge_status(
        self, params: models.BillingChargeStatusParams, *, timeout: float = 30
    ) -> models.BillingChargeStatusResult:
        return cast(
            models.BillingChargeStatusResult,
            await self._invoke("billing.charge_status", params, timeout),
        )

    async def keep_going_on_credits(
        self, params: models.BillingKeepGoingOnCreditsParams, *, timeout: float = 30
    ) -> models.BillingMutationResult:
        return cast(
            models.BillingMutationResult,
            await self._invoke("billing.keep_going_on_credits", params, timeout),
        )

    async def state(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.BillingStateResult:
        return cast(
            models.BillingStateResult,
            await self._invoke("billing.state", params, timeout),
        )

    async def step_up(
        self, params: models.BillingStepUpParams, *, timeout: float = 30
    ) -> models.BillingStepUpResult:
        return cast(
            models.BillingStepUpResult,
            await self._invoke("billing.step_up", params, timeout),
        )
