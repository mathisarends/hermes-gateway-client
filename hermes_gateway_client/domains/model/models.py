# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams
from hermes_gateway_client.domains.models import PlanUsage


class ModelCapabilities(IncomingModel):
    fast: bool
    ultrafast: bool = False
    daybreak: bool = False
    reasoning: bool
    can_disable_reasoning: bool | None = None


class ModelDisconnectParams(RequestParams):
    slug: str
    session_id: str | None = None


class ModelDisconnectResult(IncomingModel):
    slug: str
    name: str
    disconnected: bool


class ModelOptionsParams(RequestParams):
    profile: str | None = None
    session_id: str | None = None
    explicit_only: bool = False
    include_unconfigured: bool = False
    refresh: bool = False


class ModelPricing(IncomingModel):
    input: str
    output: str
    cache: str | None = None
    free: bool
    discount_percent: int | None = None
    was_input: str | None = None
    was_output: str | None = None


class ModelSaveKeyParams(RequestParams):
    slug: str
    api_key: str
    session_id: str | None = None


class ProviderLimit(IncomingModel):
    scope: Literal["account", "models"]
    resets_at: str | None = None
    models: Annotated[dict[str, str] | None, Field(title="Models")] = None


class ProviderUsageWindow(IncomingModel):
    label: str
    used_percent: float
    resets_at: str | None = None
    scope: Literal["account", "model"] = "account"


class ProviderUsageAccount(IncomingModel):
    id: str
    label: str = ""
    windows: Annotated[list[ProviderUsageWindow] | MISSING, Field(title="Windows")] = (
        MISSING
    )
    state: Literal["ready", "limited", "unknown", "unavailable"]
    resets_at: str | None = None


class ProviderUsage(IncomingModel):
    windows: Annotated[list[ProviderUsageWindow] | MISSING, Field(title="Windows")] = (
        MISSING
    )
    accounts: Annotated[list[ProviderUsageAccount] | None, Field(title="Accounts")] = (
        None
    )


class ModelOptionProvider(IncomingModel):
    slug: str
    name: str
    models: Annotated[list[str] | MISSING, Field(title="Models")] = MISSING
    total_models: int | None = None
    is_current: bool | None = None
    is_user_defined: bool | None = None
    source: str | None = None
    aliases: Annotated[list[str] | None, Field(title="Aliases")] = None
    api_url: str | None = None
    auth_type: str | None = None
    authenticated: bool | None = None
    key_env: str | None = None
    warning: str | None = None
    featured_models: Annotated[list[str] | None, Field(title="Featured Models")] = None
    capabilities: Annotated[
        dict[str, ModelCapabilities] | None, Field(title="Capabilities")
    ] = None
    pricing: Annotated[dict[str, ModelPricing] | None, Field(title="Pricing")] = None
    pricing_pending: bool | None = None
    free_tier: bool | None = None
    free_tier_pending: bool | None = None
    free_tier_row: bool | None = None
    unavailable_models: Annotated[
        list[str] | None, Field(title="Unavailable Models")
    ] = None
    plan_usage: PlanUsage | None = None
    usage_levels: Annotated[dict[str, str] | None, Field(title="Usage Levels")] = None
    limit: ProviderLimit | None = None
    usage: ProviderUsage | None = None


class ModelOptionsResult(IncomingModel):
    providers: Annotated[list[ModelOptionProvider], Field(title="Providers")]
    model: str = ""
    provider: str = ""


class ModelSaveKeyResult(IncomingModel):
    provider: ModelOptionProvider
