# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._model import IncomingModel, RequestParams
from hermes_gateway_client.domains.models import PlanUsage, UsageModel


class BillingPendingChangeResult(IncomingModel):
    ok: bool
    error: str | None = None
    message: str | None = None
    portal_url: str | None = None
    retry_after: int | float | None = None
    payload: Annotated[dict[str, Any] | None, Field(title="Payload")] = None
    actor: str | None = None
    code: str | None = None
    recovery: str | None = None


class CurrentSubscription(IncomingModel):
    tier_id: str | None = None
    tier_name: str | None = None
    monthly_credits: str | None = None
    credits_remaining: str | None = None
    cycle_ends_at: str | None = None
    pending_downgrade_tier_name: str | None = None
    pending_downgrade_at: str | None = None
    pending_downgrade_display: str | None = None
    cancel_at_period_end: bool
    cancellation_effective_at: str | None = None
    cancellation_effective_display: str | None = None


class SubscriptionChangeEffect(
    RootModel[Literal["charge_now", "scheduled", "no_op", "blocked"]]
):
    root: Annotated[
        Literal["charge_now", "scheduled", "no_op", "blocked"],
        Field(title="SubscriptionChangeEffect"),
    ]


class SubscriptionChangeParams(RequestParams):
    profile: str | None = None
    subscription_type_id: str | None = None
    cancel: bool = False


class SubscriptionContext(RootModel[Literal["personal", "team"]]):
    root: Annotated[Literal["personal", "team"], Field(title="SubscriptionContext")]


class SubscriptionPreviewParams(RequestParams):
    profile: str | None = None
    subscription_type_id: str | None = None


class SubscriptionPreviewResult(IncomingModel):
    ok: bool
    error: str | None = None
    message: str | None = None
    portal_url: str | None = None
    retry_after: int | float | None = None
    payload: Annotated[dict[str, Any] | None, Field(title="Payload")] = None
    actor: str | None = None
    code: str | None = None
    recovery: str | None = None
    effect: Literal["charge_now", "scheduled", "no_op", "blocked"] | None = None
    reason: str | None = None
    current_tier_id: str | None = None
    current_tier_name: str | None = None
    target_tier_id: str | None = None
    target_tier_name: str | None = None
    monthly_credits_delta: str | None = None
    amount_due_now_cents: int | None = None
    effective_at: str | None = None


class SubscriptionTierOption(IncomingModel):
    tier_id: str
    name: str
    tier_order: int
    dollars_per_month_display: str
    monthly_credits: str | None = None
    is_current: bool
    is_enabled: bool


class SubscriptionUpgradeParams(RequestParams):
    profile: str | None = None
    subscription_type_id: str | None = None
    idempotency_key: str | None = None


class SubscriptionUpgradeResult(IncomingModel):
    ok: bool
    error: str | None = None
    message: str | None = None
    portal_url: str | None = None
    retry_after: int | float | None = None
    payload: Annotated[dict[str, Any] | None, Field(title="Payload")] = None
    actor: str | None = None
    code: str | None = None
    recovery: str | None = None
    status: str | None = None
    target_tier_name: str | None = None
    recovery_url: str | None = None
    reason: str | None = None
    idempotency_key: str | None = None


class SubscriptionStateResult(IncomingModel):
    ok: bool
    logged_in: bool
    is_admin: bool | None = None
    can_change_plan: bool | None = None
    org_name: str | None = None
    org_id: str | None = None
    role: str | None = None
    context: Literal["personal", "team"] | None = None
    current: CurrentSubscription | None = None
    tiers: Annotated[list[SubscriptionTierOption] | None, Field(title="Tiers")] = None
    portal_url: str | None = None
    error: str | None = None
    usage: UsageModel | None = None
    plan_usage: PlanUsage | None = None
