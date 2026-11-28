# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._model import IncomingModel, RequestParams
from hermes_gateway_client.domains.models import PlanUsage, UsageModel


class AutoReloadCardKind(RootModel[Literal["canonical", "distinct", "none"]]):
    root: Annotated[
        Literal["canonical", "distinct", "none"], Field(title="AutoReloadCardKind")
    ]


class BillingAutoReloadCard(IncomingModel):
    kind: Annotated[
        Literal["canonical", "distinct", "none"], Field(title="AutoReloadCardKind")
    ]
    payment_method_id: str | None = None
    brand: str | None = None
    last4: str | None = None


class BillingAutoReloadParams(RequestParams):
    profile: str | None = None
    enabled: bool = False
    threshold: float | str | None = None
    top_up_amount: float | str | None = None


class BillingCardInfo(IncomingModel):
    brand: str
    last4: str
    masked: str
    display: str | None = None
    resolved_via: str | None = None


class BillingChargeParams(RequestParams):
    profile: str | None = None
    amount_usd: float | str | None = None
    idempotency_key: str | None = None


class BillingChargeResult(IncomingModel):
    ok: bool
    error: str | None = None
    message: str | None = None
    portal_url: str | None = None
    retry_after: int | float | None = None
    payload: Annotated[dict[str, Any] | None, Field(title="Payload")] = None
    actor: str | None = None
    code: str | None = None
    recovery: str | None = None
    charge_id: str | None = None
    idempotency_key: str | None = None


class BillingChargeStatusParams(RequestParams):
    profile: str | None = None
    charge_id: str | None = None


class BillingChargeStatusResult(IncomingModel):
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
    amount_usd: str | float | None = None
    settled_at: str | None = None
    reason: str | None = None


class BillingKeepGoingOnCreditsParams(RequestParams):
    profile: str | None = None
    enabled: bool = False


class BillingMonthlyCap(IncomingModel):
    limit_usd: str | None = None
    limit_display: str
    spent_this_month_usd: str | None = None
    spent_display: str
    is_default_ceiling: bool


class BillingMutationResult(IncomingModel):
    ok: bool
    error: str | None = None
    message: str | None = None
    portal_url: str | None = None
    retry_after: int | float | None = None
    payload: Annotated[dict[str, Any] | None, Field(title="Payload")] = None
    actor: str | None = None
    code: str | None = None
    recovery: str | None = None


class BillingPaymentMethod(IncomingModel):
    kind: Annotated[
        Literal["card", "link", "unknown"], Field(title="PaymentMethodKind")
    ]
    brand: str | None = None
    last4: str | None = None
    wallet: str | None = None
    email: str | None = None
    raw_kind: str | None = None
    resolved_via: str | None = None


class BillingStepUpParams(RequestParams):
    profile: str | None = None
    session_id: str | None = None


class BillingStepUpResult(IncomingModel):
    ok: bool
    error: str | None = None
    message: str | None = None
    portal_url: str | None = None
    retry_after: int | float | None = None
    payload: Annotated[dict[str, Any] | None, Field(title="Payload")] = None
    actor: str | None = None
    code: str | None = None
    recovery: str | None = None
    granted: bool | None = None


class BillingStepUpVerificationPayload(IncomingModel):
    verification_url: str
    user_code: str


class PaymentMethodKind(RootModel[Literal["card", "link", "unknown"]]):
    root: Annotated[
        Literal["card", "link", "unknown"], Field(title="PaymentMethodKind")
    ]


class BillingAutoReload(IncomingModel):
    enabled: bool
    threshold_usd: str | None = None
    threshold_display: str
    reload_to_usd: str | None = None
    reload_to_display: str
    card: BillingAutoReloadCard | None = None


class BillingStateResult(IncomingModel):
    ok: bool
    logged_in: bool
    free_tier_account: bool = False
    free_tier_model: str | None = None
    org_name: str | None = None
    org_slug: str | None = None
    role: str | None = None
    is_admin: bool | None = None
    can_change_plan: bool | None = None
    can_charge: bool | None = None
    balance_usd: str | None = None
    balance_display: str | None = None
    cli_billing_enabled: bool | None = None
    charge_presets: Annotated[list[str] | None, Field(title="Charge Presets")] = None
    charge_presets_display: Annotated[
        list[str] | None, Field(title="Charge Presets Display")
    ] = None
    min_usd: str | None = None
    max_usd: str | None = None
    card: BillingCardInfo | None = None
    payment_method: BillingPaymentMethod | None = None
    monthly_cap: BillingMonthlyCap | None = None
    auto_reload: BillingAutoReload | None = None
    keep_going_on_credits: bool | None = None
    portal_url: str | None = None
    error: str | None = None
    usage: UsageModel | None = None
    plan_usage: PlanUsage | None = None
