# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcNamespace

from .models import (
    BillingAutoReloadParams,
    BillingChargeParams,
    BillingChargeResult,
    BillingChargeStatusParams,
    BillingChargeStatusResult,
    BillingKeepGoingOnCreditsParams,
    BillingMutationResult,
    BillingStateResult,
    BillingStepUpParams,
    BillingStepUpResult,
)


class BillingApi(RpcNamespace):
    async def auto_reload(
        self, params: BillingAutoReloadParams | None = None, *, timeout: float = 30
    ) -> BillingMutationResult:
        """Enable/disable auto top-up with its threshold and reload amount
        (billing:manage)."""
        return await self._call(
            "billing.auto_reload", params, BillingMutationResult, timeout=timeout
        )

    async def charge(
        self, params: BillingChargeParams | None = None, *, timeout: float = 30
    ) -> BillingChargeResult:
        """Start a one-off top-up charge (billing:manage, idempotent)."""
        return await self._call(
            "billing.charge", params, BillingChargeResult, timeout=timeout
        )

    async def charge_status(
        self, params: BillingChargeStatusParams | None = None, *, timeout: float = 30
    ) -> BillingChargeStatusResult:
        """Poll one charge by id."""
        return await self._call(
            "billing.charge_status", params, BillingChargeStatusResult, timeout=timeout
        )

    async def keep_going_on_credits(
        self,
        params: BillingKeepGoingOnCreditsParams | None = None,
        *,
        timeout: float = 30,
    ) -> BillingMutationResult:
        """Window plans: turn 'Keep going on credits' on/off (billing:manage)."""
        return await self._call(
            "billing.keep_going_on_credits",
            params,
            BillingMutationResult,
            timeout=timeout,
        )

    async def state(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> BillingStateResult:
        """Read-only billing view (no scope); the Nous free tier is answered
        locally without a portal call."""
        return await self._call(
            "billing.state", params, BillingStateResult, timeout=timeout
        )

    async def step_up(
        self, params: BillingStepUpParams | None = None, *, timeout: float = 30
    ) -> BillingStepUpResult:
        """Run the billing:manage device flow; the URL/code arrive via
        billing.step_up.verification."""
        return await self._call(
            "billing.step_up", params, BillingStepUpResult, timeout=timeout
        )
