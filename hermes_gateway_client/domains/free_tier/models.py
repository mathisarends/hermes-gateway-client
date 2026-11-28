# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.rpc import RequestParams


class FreeTierChallengeType(StrEnum):
    BROWSER = "browser"


class FreeTierAckNoticeResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    acked: Annotated[bool, Field(title="Acked")]


class FreeTierChallengePayload(BaseModel):
    model_config = ConfigDict(extra="allow")
    type: Annotated[Literal[FreeTierChallengeType.BROWSER], Field(title="Type")]
    url: Annotated[str, Field(title="Url")]
    required: Annotated[bool, Field(title="Required")]
    expires_in: Annotated[int, Field(title="Expires In")]
    message: Annotated[str, Field(title="Message")]
    attempt: Annotated[int, Field(title="Attempt")] = 0


class FreeTierChallengeResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    accepted: Annotated[bool, Field(title="Accepted")]


class FreeTierChallengeResultParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[str | None, Field(title="Profile")] = None
    url: Annotated[str, Field(title="Url")]
    attempt: Annotated[int, Field(title="Attempt")] = 0
    outcome: Annotated[
        Literal[
            "done", "failed", "closed", "timeout", "refused", "error", "unsupported"
        ],
        Field(title="Outcome"),
    ]


class FreeTierClaimNudgeParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[str | None, Field(title="Profile")] = None
    kind: Annotated[Literal["trial", "connector"], Field(title="Kind")] = "trial"


class FreeTierClaimNudgeResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    claimed: Annotated[bool, Field(title="Claimed")]


class FreeTierProvisionResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    has_guest: Annotated[bool, Field(title="Has Guest")]
    enabled: Annotated[bool, Field(title="Enabled")]
    error: Annotated[str | None, Field(title="Error")] = None
    error_code: Annotated[str | None, Field(title="Error Code")] = None
    retryable: Annotated[bool | None, Field(title="Retryable")] = None
    retry_after: Annotated[int | None, Field(title="Retry After")] = None


class FreeTierStatusResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    has_guest: Annotated[bool, Field(title="Has Guest")]
    enabled: Annotated[bool, Field(title="Enabled")]
    available: Annotated[bool, Field(title="Available")]
    notice_pending: Annotated[bool, Field(title="Notice Pending")]
    model: Annotated[str, Field(title="Model")]
    label: Annotated[str, Field(title="Label")]
    error: Annotated[str | None, Field(title="Error")] = None
    error_code: Annotated[str | None, Field(title="Error Code")] = None
    retryable: Annotated[bool | None, Field(title="Retryable")] = None
    retry_after: Annotated[int | None, Field(title="Retry After")] = None
    challenge: FreeTierChallengePayload | None = None
    nudge_due_in: Annotated[int | None, Field(title="Nudge Due In")] = None
    connector_nudge_due_in: Annotated[
        int | None, Field(title="Connector Nudge Due In")
    ] = None
