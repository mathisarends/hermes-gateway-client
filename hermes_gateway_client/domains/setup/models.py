# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from hermes_gateway_client._model import IncomingModel, RequestParams


class SetupReadyPayload(IncomingModel):
    provider_configured: bool
    inference_provider: str
    free_tier_account: bool
    free_tier_route: bool
    has_identity: bool
    other_providers: bool
    error: str = ""
    error_code: str | None = None
    retryable: bool | None = None
    retry_after: int | None = None
    finished_at: float


class SetupRuntimeCheckParams(RequestParams):
    profile: str | None = None
    provider: str | None = None


class SetupRuntimeCheckResult(IncomingModel):
    ok: bool
    provider: str | None = None
    model: str | None = None
    source: str | None = None
    error: str | None = None
    error_code: str | None = None
    free_tier_route: bool | None = None
    profile: str | None = None


class SetupStatusResult(IncomingModel):
    provider_configured: bool | None = None
    ready: bool | None = None
    free_tier_account: bool | None = None
    free_tier_route: bool | None = None
    other_providers: bool | None = None
    inference_provider: str | None = None
    profile: str | None = None
    ok: bool | None = None
    error: str | None = None
    error_code: str | None = None
    retryable: bool | None = None
    retry_after: int | None = None
