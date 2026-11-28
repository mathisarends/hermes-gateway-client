# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from .shared import PlanUsage, UsageModel


class BillingPendingChangeResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    error: Annotated[str | None, Field(title="Error")] = None
    message: Annotated[str | None, Field(title="Message")] = None
    portal_url: Annotated[str | None, Field(title="Portal Url")] = None
    retry_after: Annotated[int | float | None, Field(title="Retry After")] = None
    payload: Annotated[dict[str, Any] | None, Field(title="Payload")] = None
    actor: Annotated[str | None, Field(title="Actor")] = None
    code: Annotated[str | None, Field(title="Code")] = None
    recovery: Annotated[str | None, Field(title="Recovery")] = None


class CurrentSubscription(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    tier_id: Annotated[str | None, Field(title="Tier Id")] = None
    tier_name: Annotated[str | None, Field(title="Tier Name")] = None
    monthly_credits: Annotated[str | None, Field(title="Monthly Credits")] = None
    credits_remaining: Annotated[str | None, Field(title="Credits Remaining")] = None
    cycle_ends_at: Annotated[str | None, Field(title="Cycle Ends At")] = None
    pending_downgrade_tier_name: Annotated[
        str | None, Field(title="Pending Downgrade Tier Name")
    ] = None
    pending_downgrade_at: Annotated[str | None, Field(title="Pending Downgrade At")] = (
        None
    )
    pending_downgrade_display: Annotated[
        str | None, Field(title="Pending Downgrade Display")
    ] = None
    cancel_at_period_end: Annotated[bool, Field(title="Cancel At Period End")]
    cancellation_effective_at: Annotated[
        str | None, Field(title="Cancellation Effective At")
    ] = None
    cancellation_effective_display: Annotated[
        str | None, Field(title="Cancellation Effective Display")
    ] = None


class SubscriptionChangeEffect(
    RootModel[Literal["charge_now", "scheduled", "no_op", "blocked"]]
):
    root: Annotated[
        Literal["charge_now", "scheduled", "no_op", "blocked"],
        Field(title="SubscriptionChangeEffect"),
    ]


class SubscriptionChangeParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    subscription_type_id: Annotated[str | None, Field(title="Subscription Type Id")] = (
        None
    )
    cancel: Annotated[bool, Field(title="Cancel")] = False


class SubscriptionContext(RootModel[Literal["personal", "team"]]):
    root: Annotated[Literal["personal", "team"], Field(title="SubscriptionContext")]


class SubscriptionPreviewParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    subscription_type_id: Annotated[str | None, Field(title="Subscription Type Id")] = (
        None
    )


class SubscriptionPreviewResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    error: Annotated[str | None, Field(title="Error")] = None
    message: Annotated[str | None, Field(title="Message")] = None
    portal_url: Annotated[str | None, Field(title="Portal Url")] = None
    retry_after: Annotated[int | float | None, Field(title="Retry After")] = None
    payload: Annotated[dict[str, Any] | None, Field(title="Payload")] = None
    actor: Annotated[str | None, Field(title="Actor")] = None
    code: Annotated[str | None, Field(title="Code")] = None
    recovery: Annotated[str | None, Field(title="Recovery")] = None
    effect: Literal["charge_now", "scheduled", "no_op", "blocked"] | None = None
    reason: Annotated[str | None, Field(title="Reason")] = None
    current_tier_id: Annotated[str | None, Field(title="Current Tier Id")] = None
    current_tier_name: Annotated[str | None, Field(title="Current Tier Name")] = None
    target_tier_id: Annotated[str | None, Field(title="Target Tier Id")] = None
    target_tier_name: Annotated[str | None, Field(title="Target Tier Name")] = None
    monthly_credits_delta: Annotated[
        str | None, Field(title="Monthly Credits Delta")
    ] = None
    amount_due_now_cents: Annotated[int | None, Field(title="Amount Due Now Cents")] = (
        None
    )
    effective_at: Annotated[str | None, Field(title="Effective At")] = None


class SubscriptionTierOption(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    tier_id: Annotated[str, Field(title="Tier Id")]
    name: Annotated[str, Field(title="Name")]
    tier_order: Annotated[int, Field(title="Tier Order")]
    dollars_per_month_display: Annotated[str, Field(title="Dollars Per Month Display")]
    monthly_credits: Annotated[str | None, Field(title="Monthly Credits")] = None
    is_current: Annotated[bool, Field(title="Is Current")]
    is_enabled: Annotated[bool, Field(title="Is Enabled")]


class SubscriptionUpgradeParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    subscription_type_id: Annotated[str | None, Field(title="Subscription Type Id")] = (
        None
    )
    idempotency_key: Annotated[str | None, Field(title="Idempotency Key")] = None


class SubscriptionUpgradeResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    error: Annotated[str | None, Field(title="Error")] = None
    message: Annotated[str | None, Field(title="Message")] = None
    portal_url: Annotated[str | None, Field(title="Portal Url")] = None
    retry_after: Annotated[int | float | None, Field(title="Retry After")] = None
    payload: Annotated[dict[str, Any] | None, Field(title="Payload")] = None
    actor: Annotated[str | None, Field(title="Actor")] = None
    code: Annotated[str | None, Field(title="Code")] = None
    recovery: Annotated[str | None, Field(title="Recovery")] = None
    status: Annotated[str | None, Field(title="Status")] = None
    target_tier_name: Annotated[str | None, Field(title="Target Tier Name")] = None
    recovery_url: Annotated[str | None, Field(title="Recovery Url")] = None
    reason: Annotated[str | None, Field(title="Reason")] = None
    idempotency_key: Annotated[str | None, Field(title="Idempotency Key")] = None


class SubscriptionStateResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    logged_in: Annotated[bool, Field(title="Logged In")]
    is_admin: Annotated[bool | None, Field(title="Is Admin")] = None
    can_change_plan: Annotated[bool | None, Field(title="Can Change Plan")] = None
    org_name: Annotated[str | None, Field(title="Org Name")] = None
    org_id: Annotated[str | None, Field(title="Org Id")] = None
    role: Annotated[str | None, Field(title="Role")] = None
    context: Literal["personal", "team"] | None = None
    current: CurrentSubscription | None = None
    tiers: Annotated[list[SubscriptionTierOption] | None, Field(title="Tiers")] = None
    portal_url: Annotated[str | None, Field(title="Portal Url")] = None
    error: Annotated[str | None, Field(title="Error")] = None
    usage: UsageModel | None = None
    plan_usage: PlanUsage | None = None
