# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field


class SetupReadyPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    provider_configured: Annotated[bool, Field(title="Provider Configured")]
    inference_provider: Annotated[str, Field(title="Inference Provider")]
    free_tier_account: Annotated[bool, Field(title="Free Tier Account")]
    free_tier_route: Annotated[bool, Field(title="Free Tier Route")]
    has_identity: Annotated[bool, Field(title="Has Identity")]
    other_providers: Annotated[bool, Field(title="Other Providers")]
    error: Annotated[str, Field(title="Error")] = ""
    error_code: Annotated[str | None, Field(title="Error Code")] = None
    retryable: Annotated[bool | None, Field(title="Retryable")] = None
    retry_after: Annotated[int | None, Field(title="Retry After")] = None
    finished_at: Annotated[float, Field(title="Finished At")]


class SetupRuntimeCheckParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    provider: Annotated[str | None, Field(title="Provider")] = None


class SetupRuntimeCheckResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    provider: Annotated[str | None, Field(title="Provider")] = None
    model: Annotated[str | None, Field(title="Model")] = None
    source: Annotated[str | None, Field(title="Source")] = None
    error: Annotated[str | None, Field(title="Error")] = None
    error_code: Annotated[str | None, Field(title="Error Code")] = None
    free_tier_route: Annotated[bool | None, Field(title="Free Tier Route")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class SetupStatusResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    provider_configured: Annotated[bool | None, Field(title="Provider Configured")] = (
        None
    )
    ready: Annotated[bool | None, Field(title="Ready")] = None
    free_tier_account: Annotated[bool | None, Field(title="Free Tier Account")] = None
    free_tier_route: Annotated[bool | None, Field(title="Free Tier Route")] = None
    other_providers: Annotated[bool | None, Field(title="Other Providers")] = None
    inference_provider: Annotated[str | None, Field(title="Inference Provider")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None
    ok: Annotated[bool | None, Field(title="Ok")] = None
    error: Annotated[str | None, Field(title="Error")] = None
    error_code: Annotated[str | None, Field(title="Error Code")] = None
    retryable: Annotated[bool | None, Field(title="Retryable")] = None
    retry_after: Annotated[int | None, Field(title="Retry After")] = None
