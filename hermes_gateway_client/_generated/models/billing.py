# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from .shared import PlanUsage, UsageModel


class AutoReloadCardKind(RootModel[Literal["canonical", "distinct", "none"]]):
    root: Annotated[
        Literal["canonical", "distinct", "none"], Field(title="AutoReloadCardKind")
    ]


class BillingAutoReloadCard(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    kind: Annotated[
        Literal["canonical", "distinct", "none"], Field(title="AutoReloadCardKind")
    ]
    payment_method_id: Annotated[str | None, Field(title="Payment Method Id")] = None
    brand: Annotated[str | None, Field(title="Brand")] = None
    last4: Annotated[str | None, Field(title="Last4")] = None


class BillingAutoReloadParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    enabled: Annotated[bool, Field(title="Enabled")] = False
    threshold: Annotated[float | str | None, Field(title="Threshold")] = None
    top_up_amount: Annotated[float | str | None, Field(title="Top Up Amount")] = None


class BillingCardInfo(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    brand: Annotated[str, Field(title="Brand")]
    last4: Annotated[str, Field(title="Last4")]
    masked: Annotated[str, Field(title="Masked")]
    display: Annotated[str | None, Field(title="Display")] = None
    resolved_via: Annotated[str | None, Field(title="Resolved Via")] = None


class BillingChargeParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    amount_usd: Annotated[float | str | None, Field(title="Amount Usd")] = None
    idempotency_key: Annotated[str | None, Field(title="Idempotency Key")] = None


class BillingChargeResult(BaseModel):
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
    charge_id: Annotated[str | None, Field(title="Charge Id")] = None
    idempotency_key: Annotated[str | None, Field(title="Idempotency Key")] = None


class BillingChargeStatusParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    charge_id: Annotated[str | None, Field(title="Charge Id")] = None


class BillingChargeStatusResult(BaseModel):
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
    amount_usd: Annotated[str | float | None, Field(title="Amount Usd")] = None
    settled_at: Annotated[str | None, Field(title="Settled At")] = None
    reason: Annotated[str | None, Field(title="Reason")] = None


class BillingKeepGoingOnCreditsParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    enabled: Annotated[bool, Field(title="Enabled")] = False


class BillingMonthlyCap(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    limit_usd: Annotated[str | None, Field(title="Limit Usd")] = None
    limit_display: Annotated[str, Field(title="Limit Display")]
    spent_this_month_usd: Annotated[str | None, Field(title="Spent This Month Usd")] = (
        None
    )
    spent_display: Annotated[str, Field(title="Spent Display")]
    is_default_ceiling: Annotated[bool, Field(title="Is Default Ceiling")]


class BillingMutationResult(BaseModel):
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


class BillingPaymentMethod(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    kind: Annotated[
        Literal["card", "link", "unknown"], Field(title="PaymentMethodKind")
    ]
    brand: Annotated[str | None, Field(title="Brand")] = None
    last4: Annotated[str | None, Field(title="Last4")] = None
    wallet: Annotated[str | None, Field(title="Wallet")] = None
    email: Annotated[str | None, Field(title="Email")] = None
    raw_kind: Annotated[str | None, Field(title="Raw Kind")] = None
    resolved_via: Annotated[str | None, Field(title="Resolved Via")] = None


class BillingStepUpParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    session_id: Annotated[str | None, Field(title="Session Id")] = None


class BillingStepUpResult(BaseModel):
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
    granted: Annotated[bool | None, Field(title="Granted")] = None


class BillingStepUpVerificationPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    verification_url: Annotated[str, Field(title="Verification Url")]
    user_code: Annotated[str, Field(title="User Code")]


class PaymentMethodKind(RootModel[Literal["card", "link", "unknown"]]):
    root: Annotated[
        Literal["card", "link", "unknown"], Field(title="PaymentMethodKind")
    ]


class BillingAutoReload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    enabled: Annotated[bool, Field(title="Enabled")]
    threshold_usd: Annotated[str | None, Field(title="Threshold Usd")] = None
    threshold_display: Annotated[str, Field(title="Threshold Display")]
    reload_to_usd: Annotated[str | None, Field(title="Reload To Usd")] = None
    reload_to_display: Annotated[str, Field(title="Reload To Display")]
    card: BillingAutoReloadCard | None = None


class BillingStateResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    logged_in: Annotated[bool, Field(title="Logged In")]
    free_tier_account: Annotated[bool, Field(title="Free Tier Account")] = False
    free_tier_model: Annotated[str | None, Field(title="Free Tier Model")] = None
    org_name: Annotated[str | None, Field(title="Org Name")] = None
    org_slug: Annotated[str | None, Field(title="Org Slug")] = None
    role: Annotated[str | None, Field(title="Role")] = None
    is_admin: Annotated[bool | None, Field(title="Is Admin")] = None
    can_change_plan: Annotated[bool | None, Field(title="Can Change Plan")] = None
    can_charge: Annotated[bool | None, Field(title="Can Charge")] = None
    balance_usd: Annotated[str | None, Field(title="Balance Usd")] = None
    balance_display: Annotated[str | None, Field(title="Balance Display")] = None
    cli_billing_enabled: Annotated[bool | None, Field(title="Cli Billing Enabled")] = (
        None
    )
    charge_presets: Annotated[list[str] | None, Field(title="Charge Presets")] = None
    charge_presets_display: Annotated[
        list[str] | None, Field(title="Charge Presets Display")
    ] = None
    min_usd: Annotated[str | None, Field(title="Min Usd")] = None
    max_usd: Annotated[str | None, Field(title="Max Usd")] = None
    card: BillingCardInfo | None = None
    payment_method: BillingPaymentMethod | None = None
    monthly_cap: BillingMonthlyCap | None = None
    auto_reload: BillingAutoReload | None = None
    keep_going_on_credits: Annotated[
        bool | None, Field(title="Keep Going On Credits")
    ] = None
    portal_url: Annotated[str | None, Field(title="Portal Url")] = None
    error: Annotated[str | None, Field(title="Error")] = None
    usage: UsageModel | None = None
    plan_usage: PlanUsage | None = None
