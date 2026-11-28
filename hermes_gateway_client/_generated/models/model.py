# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field

from ._missing import MISSING
from .shared import PlanUsage


class ModelCapabilities(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    fast: Annotated[bool, Field(title="Fast")]
    ultrafast: Annotated[bool, Field(title="Ultrafast")] = False
    daybreak: Annotated[bool, Field(title="Daybreak")] = False
    reasoning: Annotated[bool, Field(title="Reasoning")]
    can_disable_reasoning: Annotated[
        bool | None, Field(title="Can Disable Reasoning")
    ] = None


class ModelDisconnectParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    slug: Annotated[str, Field(title="Slug")]
    session_id: Annotated[str | None, Field(title="Session Id")] = None


class ModelDisconnectResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    slug: Annotated[str, Field(title="Slug")]
    name: Annotated[str, Field(title="Name")]
    disconnected: Annotated[bool, Field(title="Disconnected")]


class ModelOptionsParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    explicit_only: Annotated[bool, Field(title="Explicit Only")] = False
    include_unconfigured: Annotated[bool, Field(title="Include Unconfigured")] = False
    refresh: Annotated[bool, Field(title="Refresh")] = False


class ModelPricing(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    input: Annotated[str, Field(title="Input")]
    output: Annotated[str, Field(title="Output")]
    cache: Annotated[str | None, Field(title="Cache")] = None
    free: Annotated[bool, Field(title="Free")]
    discount_percent: Annotated[int | None, Field(title="Discount Percent")] = None
    was_input: Annotated[str | None, Field(title="Was Input")] = None
    was_output: Annotated[str | None, Field(title="Was Output")] = None


class ModelSaveKeyParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    slug: Annotated[str, Field(title="Slug")]
    api_key: Annotated[str, Field(title="Api Key")]
    session_id: Annotated[str | None, Field(title="Session Id")] = None


class ProviderLimit(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    scope: Annotated[Literal["account", "models"], Field(title="Scope")]
    resets_at: Annotated[str | None, Field(title="Resets At")] = None
    models: Annotated[dict[str, str] | None, Field(title="Models")] = None


class ProviderUsageWindow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    label: Annotated[str, Field(title="Label")]
    used_percent: Annotated[float, Field(title="Used Percent")]
    resets_at: Annotated[str | None, Field(title="Resets At")] = None
    scope: Annotated[Literal["account", "model"], Field(title="Scope")] = "account"


class ProviderUsageAccount(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    label: Annotated[str, Field(title="Label")] = ""
    windows: Annotated[list[ProviderUsageWindow] | MISSING, Field(title="Windows")] = (
        MISSING
    )
    state: Annotated[
        Literal["ready", "limited", "unknown", "unavailable"], Field(title="State")
    ]
    resets_at: Annotated[str | None, Field(title="Resets At")] = None


class ProviderUsage(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    windows: Annotated[list[ProviderUsageWindow] | MISSING, Field(title="Windows")] = (
        MISSING
    )
    accounts: Annotated[list[ProviderUsageAccount] | None, Field(title="Accounts")] = (
        None
    )


class ModelOptionProvider(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    slug: Annotated[str, Field(title="Slug")]
    name: Annotated[str, Field(title="Name")]
    models: Annotated[list[str] | MISSING, Field(title="Models")] = MISSING
    total_models: Annotated[int | None, Field(title="Total Models")] = None
    is_current: Annotated[bool | None, Field(title="Is Current")] = None
    is_user_defined: Annotated[bool | None, Field(title="Is User Defined")] = None
    source: Annotated[str | None, Field(title="Source")] = None
    aliases: Annotated[list[str] | None, Field(title="Aliases")] = None
    api_url: Annotated[str | None, Field(title="Api Url")] = None
    auth_type: Annotated[str | None, Field(title="Auth Type")] = None
    authenticated: Annotated[bool | None, Field(title="Authenticated")] = None
    key_env: Annotated[str | None, Field(title="Key Env")] = None
    warning: Annotated[str | None, Field(title="Warning")] = None
    featured_models: Annotated[list[str] | None, Field(title="Featured Models")] = None
    capabilities: Annotated[
        dict[str, ModelCapabilities] | None, Field(title="Capabilities")
    ] = None
    pricing: Annotated[dict[str, ModelPricing] | None, Field(title="Pricing")] = None
    pricing_pending: Annotated[bool | None, Field(title="Pricing Pending")] = None
    free_tier: Annotated[bool | None, Field(title="Free Tier")] = None
    free_tier_pending: Annotated[bool | None, Field(title="Free Tier Pending")] = None
    free_tier_row: Annotated[bool | None, Field(title="Free Tier Row")] = None
    unavailable_models: Annotated[
        list[str] | None, Field(title="Unavailable Models")
    ] = None
    plan_usage: PlanUsage | None = None
    usage_levels: Annotated[dict[str, str] | None, Field(title="Usage Levels")] = None
    limit: ProviderLimit | None = None
    usage: ProviderUsage | None = None


class ModelOptionsResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    providers: Annotated[list[ModelOptionProvider], Field(title="Providers")]
    model: Annotated[str, Field(title="Model")] = ""
    provider: Annotated[str, Field(title="Provider")] = ""


class ModelSaveKeyResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    provider: ModelOptionProvider
