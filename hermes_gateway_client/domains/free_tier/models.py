# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Literal

from hermes_gateway_client._model import IncomingModel, RequestParams


class FreeTierChallengeType(StrEnum):
    BROWSER = "browser"


class FreeTierAckNoticeResult(IncomingModel):
    acked: bool


class FreeTierChallengePayload(IncomingModel):
    type: Literal[FreeTierChallengeType.BROWSER]
    url: str
    required: bool
    expires_in: int
    message: str
    attempt: int = 0


class FreeTierChallengeResult(IncomingModel):
    accepted: bool


class FreeTierChallengeResultParams(RequestParams):
    profile: str | None = None
    url: str
    attempt: int = 0
    outcome: Literal[
        "done", "failed", "closed", "timeout", "refused", "error", "unsupported"
    ]


class FreeTierClaimNudgeParams(RequestParams):
    profile: str | None = None
    kind: Literal["trial", "connector"] = "trial"


class FreeTierClaimNudgeResult(IncomingModel):
    claimed: bool


class FreeTierProvisionResult(IncomingModel):
    has_guest: bool
    enabled: bool
    error: str | None = None
    error_code: str | None = None
    retryable: bool | None = None
    retry_after: int | None = None


class FreeTierStatusResult(IncomingModel):
    has_guest: bool
    enabled: bool
    available: bool
    notice_pending: bool
    model: str
    label: str
    error: str | None = None
    error_code: str | None = None
    retryable: bool | None = None
    retry_after: int | None = None
    challenge: FreeTierChallengePayload | None = None
    nudge_due_in: int | None = None
    connector_nudge_due_in: int | None = None
