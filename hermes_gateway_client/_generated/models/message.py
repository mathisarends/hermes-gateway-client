# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from ._missing import MISSING
from .shared import Usage


class BillingBlock(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    provider: Annotated[str, Field(title="Provider")]
    provider_label: Annotated[str, Field(title="Provider Label")]
    model: Annotated[str, Field(title="Model")]
    billing_url: Annotated[str | None, Field(title="Billing Url")]
    is_nous: Annotated[bool, Field(title="Is Nous")]
    message: Annotated[str, Field(title="Message")]
    unverified: Annotated[bool | None, Field(title="Unverified")] = None


class MessageDeltaPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    text: Annotated[str | None, Field(title="Text")]
    rendered: Annotated[str | None, Field(title="Rendered")] = None
    verbose: Annotated[bool | None, Field(title="Verbose")] = None
    turn_id: Annotated[str | None, Field(title="Turn Id")] = None
    segment: Annotated[int | None, Field(title="Segment")] = None
    offset: Annotated[int | None, Field(title="Offset")] = None


class MessageInterimPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    text: Annotated[str, Field(title="Text")]
    already_streamed: Annotated[bool, Field(title="Already Streamed")]
    turn_id: Annotated[str | None, Field(title="Turn Id")] = None
    segment: Annotated[int | None, Field(title="Segment")] = None


class MessageReactParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    row_id: Annotated[int | None, Field(title="Row Id")] = None
    newest_role: Annotated[str | None, Field(title="Newest Role")] = None
    emoji: Annotated[str | None, Field(title="Emoji")] = None
    author: Literal["user", "agent"] | None = None


class MessageReaction(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    emoji: Annotated[str, Field(title="Emoji")]
    author: Annotated[str, Field(title="Author")]
    at: Annotated[float | None, Field(title="At")] = None
    seen: Annotated[bool | None, Field(title="Seen")] = None


class MessageReactionPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    row_id: Annotated[int, Field(title="Row Id")]
    reactions: Annotated[list[MessageReaction], Field(title="Reactions")]
    role: Annotated[str, Field(title="Role")]


class MessageStartPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    display_kind: Annotated[str | None, Field(title="Display Kind")] = None
    display_text: Annotated[str | None, Field(title="Display Text")] = None
    notification_category: Annotated[
        str | None, Field(title="Notification Category")
    ] = None
    text: Annotated[str | None, Field(title="Text")] = None
    turn_id: Annotated[str | None, Field(title="Turn Id")] = None


class PersistedTurn(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    row_ids: Annotated[list[int], Field(title="Row Ids")]
    complete: Annotated[bool, Field(title="Complete")]
    user_row_id: Annotated[int | None, Field(title="User Row Id")] = None
    final_assistant_row_id: Annotated[
        int | None, Field(title="Final Assistant Row Id")
    ] = None
    user_row_ids: Annotated[list[int] | None, Field(title="User Row Ids")] = None
    submission_id: Annotated[str | None, Field(title="Submission Id")] = None


class ReactionAuthor(RootModel[Literal["user", "agent"]]):
    root: Annotated[Literal["user", "agent"], Field(title="ReactionAuthor")]


class TurnStatus(RootModel[Literal["complete", "error", "interrupted"]]):
    root: Annotated[
        Literal["complete", "error", "interrupted"],
        Field(description="``prompt_turn._result_status``.", title="TurnStatus"),
    ]


class UsageLimitCredits(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    action: Annotated[str, Field(title="Action")]


class UsageLimitSuggestion(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    model: Annotated[str, Field(title="Model")]
    label: Annotated[str, Field(title="Label")]
    note: Annotated[str, Field(title="Note")]
    provider: Annotated[str, Field(title="Provider")] = "nous"


class MessageReactResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    row_id: Annotated[int, Field(title="Row Id")]
    reactions: Annotated[list[MessageReaction], Field(title="Reactions")]


class UsageLimit(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    gauge_id: Annotated[str, Field(title="Gauge Id")]
    scope: Annotated[str, Field(title="Scope")]
    limit_name: Annotated[str, Field(title="Limit Name")]
    resets_at_ms: Annotated[int | None, Field(title="Resets At Ms")] = None
    message: Annotated[str, Field(title="Message")]
    suggestions: Annotated[
        list[UsageLimitSuggestion] | MISSING, Field(title="Suggestions")
    ] = MISSING
    credits: UsageLimitCredits | None = None
    current_model: Annotated[str, Field(title="Current Model")] = ""


class ErrorSurface(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    layer: Annotated[str, Field(title="Layer")]
    code: Annotated[str, Field(title="Code")]
    retryable: Annotated[bool, Field(title="Retryable")]
    provider: Annotated[str | None, Field(title="Provider")] = None
    model: Annotated[str | None, Field(title="Model")] = None
    resets_at: Annotated[float | None, Field(title="Resets At")] = None
    usage_limit: UsageLimit | None = None


class MessageCompletePayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    text: Annotated[str | Any, Field(title="Text")] = ""
    usage: Usage | None = None
    status: Literal["complete", "error", "interrupted"] | None = None
    reasoning: Annotated[str | None, Field(title="Reasoning")] = None
    warning: Annotated[str | None, Field(title="Warning")] = None
    response_previewed: Annotated[bool | None, Field(title="Response Previewed")] = None
    response_reused: Annotated[bool | None, Field(title="Response Reused")] = None
    response_transformed: Annotated[
        bool | None, Field(title="Response Transformed")
    ] = None
    billing: BillingBlock | None = None
    failure_reason: Annotated[str | None, Field(title="Failure Reason")] = None
    rendered: Annotated[str | None, Field(title="Rendered")] = None
    error: Annotated[str | None, Field(title="Error")] = None
    recoverable: Annotated[bool | None, Field(title="Recoverable")] = None
    error_surface: ErrorSurface | None = None
    partial: Annotated[bool | None, Field(title="Partial")] = None
    persisted_turn: PersistedTurn | None = None
    paused: Annotated[bool | None, Field(title="Paused")] = None
