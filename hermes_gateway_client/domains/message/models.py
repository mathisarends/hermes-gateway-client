# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams
from hermes_gateway_client.domains.models import Usage


class BillingBlock(IncomingModel):
    provider: str
    provider_label: str
    model: str
    billing_url: str | None
    is_nous: bool
    message: str
    unverified: bool | None = None


class MessageDeltaPayload(IncomingModel):
    text: str | None
    rendered: str | None = None
    verbose: bool | None = None
    turn_id: str | None = None
    segment: int | None = None
    offset: int | None = None


class MessageInterimPayload(IncomingModel):
    text: str
    already_streamed: bool
    turn_id: str | None = None
    segment: int | None = None


class MessageReactParams(RequestParams):
    session_id: str
    profile: str | None = None
    row_id: int | None = None
    newest_role: str | None = None
    emoji: str | None = None
    author: Literal["user", "agent"] | None = None


class MessageReaction(IncomingModel):
    emoji: str
    author: str
    at: float | None = None
    seen: bool | None = None


class MessageReactionPayload(IncomingModel):
    row_id: int
    reactions: Annotated[list[MessageReaction], Field(title="Reactions")]
    role: str


class MessageStartPayload(IncomingModel):
    display_kind: str | None = None
    display_text: str | None = None
    notification_category: str | None = None
    text: str | None = None
    turn_id: str | None = None


class PersistedTurn(IncomingModel):
    row_ids: Annotated[list[int], Field(title="Row Ids")]
    complete: bool
    user_row_id: int | None = None
    final_assistant_row_id: int | None = None
    user_row_ids: Annotated[list[int] | None, Field(title="User Row Ids")] = None
    submission_id: str | None = None


class ReactionAuthor(RootModel[Literal["user", "agent"]]):
    root: Annotated[Literal["user", "agent"], Field(title="ReactionAuthor")]


class TurnStatus(RootModel[Literal["complete", "error", "interrupted"]]):
    root: Annotated[
        Literal["complete", "error", "interrupted"],
        Field(description="``prompt_turn._result_status``.", title="TurnStatus"),
    ]


class UsageLimitCredits(IncomingModel):
    action: str


class UsageLimitSuggestion(IncomingModel):
    model: str
    label: str
    note: str
    provider: str = "nous"


class MessageReactResult(IncomingModel):
    row_id: int
    reactions: Annotated[list[MessageReaction], Field(title="Reactions")]


class UsageLimit(IncomingModel):
    gauge_id: str
    scope: str
    limit_name: str
    resets_at_ms: int | None = None
    message: str
    suggestions: Annotated[
        list[UsageLimitSuggestion] | MISSING, Field(title="Suggestions")
    ] = MISSING
    credits: UsageLimitCredits | None = None
    current_model: str = ""


class ErrorSurface(IncomingModel):
    layer: str
    code: str
    retryable: bool
    provider: str | None = None
    model: str | None = None
    resets_at: float | None = None
    usage_limit: UsageLimit | None = None


class MessageCompletePayload(IncomingModel):
    text: str | Any = ""
    usage: Usage | None = None
    status: Literal["complete", "error", "interrupted"] | None = None
    reasoning: str | None = None
    warning: str | None = None
    response_previewed: bool | None = None
    response_reused: bool | None = None
    response_transformed: bool | None = None
    billing: BillingBlock | None = None
    failure_reason: str | None = None
    rendered: str | None = None
    error: str | None = None
    recoverable: bool | None = None
    error_surface: ErrorSurface | None = None
    partial: bool | None = None
    persisted_turn: PersistedTurn | None = None
    paused: bool | None = None
