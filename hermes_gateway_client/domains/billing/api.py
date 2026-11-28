# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcExecutor, decode_result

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


class BillingCommand(StrEnum):
    AUTO_RELOAD = "billing.auto_reload"
    CHARGE = "billing.charge"
    CHARGE_STATUS = "billing.charge_status"
    KEEP_GOING_ON_CREDITS = "billing.keep_going_on_credits"
    STATE = "billing.state"
    STEP_UP = "billing.step_up"


class BillingApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def auto_reload(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        enabled: bool | MISSING = MISSING,
        threshold: float | str | None | MISSING = MISSING,
        top_up_amount: float | str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> BillingMutationResult:
        """Enable/disable auto top-up with its threshold and reload amount
        (billing:manage)."""
        rpc_reply = await self._executor.execute(
            method=BillingCommand.AUTO_RELOAD,
            params=BillingAutoReloadParams.from_fields(
                profile=profile,
                enabled=enabled,
                threshold=threshold,
                top_up_amount=top_up_amount,
            ),
            timeout=timeout,
        )
        return decode_result(BillingMutationResult, rpc_reply)

    async def charge(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        amount_usd: float | str | None | MISSING = MISSING,
        idempotency_key: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> BillingChargeResult:
        """Start a one-off top-up charge (billing:manage, idempotent)."""
        rpc_reply = await self._executor.execute(
            method=BillingCommand.CHARGE,
            params=BillingChargeParams.from_fields(
                profile=profile, amount_usd=amount_usd, idempotency_key=idempotency_key
            ),
            timeout=timeout,
        )
        return decode_result(BillingChargeResult, rpc_reply)

    async def charge_status(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        charge_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> BillingChargeStatusResult:
        """Poll one charge by id."""
        rpc_reply = await self._executor.execute(
            method=BillingCommand.CHARGE_STATUS,
            params=BillingChargeStatusParams.from_fields(
                profile=profile, charge_id=charge_id
            ),
            timeout=timeout,
        )
        return decode_result(BillingChargeStatusResult, rpc_reply)

    async def keep_going_on_credits(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        enabled: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> BillingMutationResult:
        """Window plans: turn 'Keep going on credits' on/off (billing:manage)."""
        rpc_reply = await self._executor.execute(
            method=BillingCommand.KEEP_GOING_ON_CREDITS,
            params=BillingKeepGoingOnCreditsParams.from_fields(
                profile=profile, enabled=enabled
            ),
            timeout=timeout,
        )
        return decode_result(BillingMutationResult, rpc_reply)

    async def state(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> BillingStateResult:
        """Read-only billing view (no scope); the Nous free tier is answered
        locally without a portal call."""
        rpc_reply = await self._executor.execute(
            method=BillingCommand.STATE,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(BillingStateResult, rpc_reply)

    async def step_up(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        session_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> BillingStepUpResult:
        """Run the billing:manage device flow; the URL/code arrive via
        billing.step_up.verification."""
        rpc_reply = await self._executor.execute(
            method=BillingCommand.STEP_UP,
            params=BillingStepUpParams.from_fields(
                profile=profile, session_id=session_id
            ),
            timeout=timeout,
        )
        return decode_result(BillingStepUpResult, rpc_reply)
