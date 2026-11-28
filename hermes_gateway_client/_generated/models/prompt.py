# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from .shared import AdmissionStatus, CanonicalSessionRef, CanonicalVoiceStopped


class CanonicalAttachment(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    path: Annotated[str, Field(title="Path")]
    mime: Annotated[str, Field(title="Mime")]


class CanonicalModelOverride(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    model: Annotated[str, Field(title="Model")]
    provider: Annotated[str | None, Field(title="Provider")] = None
    reasoning: Annotated[str | None, Field(title="Reasoning")] = None


class CanonicalReplaceQueuedParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    session_id: Annotated[str, Field(title="Session Id")]
    admission_id: Annotated[str, Field(title="Admission Id")]
    submission_id: Annotated[str, Field(title="Submission Id")]
    text: Annotated[str, Field(title="Text")]
    attachments: Annotated[
        list[CanonicalAttachment] | None, Field(title="Attachments")
    ] = None
    display_kind: Annotated[Literal["hidden"] | None, Field(title="Display Kind")] = (
        None
    )
    title_preview: Annotated[str | None, Field(title="Title Preview")] = None


class CanonicalSteerQueuedParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    session_id: Annotated[str, Field(title="Session Id")]
    admission_id: Annotated[str, Field(title="Admission Id")]


class CanonicalTurnAuthor(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    id: Annotated[str | None, Field(title="Id")] = None
    name: Annotated[str | None, Field(title="Name")] = None
    is_bot: Annotated[bool, Field(title="Is Bot")] = False
    origin: Annotated[str | None, Field(title="Origin")] = None


class PromptCancelParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    admission_id: Annotated[str, Field(title="Admission Id")]


class PromptReceiptParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    admission_id: Annotated[str, Field(title="Admission Id")]
    include_result: Annotated[bool | None, Field(title="Include Result")] = None


class PromptReceiptResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    admission_id: Annotated[str, Field(title="Admission Id")]
    ref: CanonicalSessionRef
    sequence: Annotated[int, Field(title="Sequence")]
    status: Annotated[
        Literal["queued", "started", "unknown", "terminal"], Field(title="Status")
    ]
    outcome: Annotated[str | None, Field(title="Outcome")]
    authority_epoch: Annotated[int, Field(title="Authority Epoch")]
    execution_generation: Annotated[int | None, Field(title="Execution Generation")]
    result: Annotated[Any, Field(title="Result")] = None
    usage: Annotated[dict[str, Any] | None, Field(title="Usage")] = None


class PromptResolveUnknownParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    admission_id: Annotated[str, Field(title="Admission Id")]
    execution_generation: Annotated[int, Field(title="Execution Generation")]


class PromptSubmitParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    text: Annotated[Any, Field(title="Text")] = ""
    display_kind: Annotated[str | None, Field(title="Display Kind")] = None
    interrupted: Annotated[bool | None, Field(title="Interrupted")] = None
    queued: Annotated[bool | None, Field(title="Queued")] = None
    surface: Annotated[str | None, Field(title="Surface")] = None
    voice_context: Annotated[str | None, Field(title="Voice Context")] = None
    voice_turn: Annotated[bool | None, Field(title="Voice Turn")] = None
    title_preview: Annotated[str | None, Field(title="Title Preview")] = None
    truncate_before_user_ordinal: Annotated[
        int | None, Field(title="Truncate Before User Ordinal")
    ] = None
    truncate_before_row_id: Annotated[
        int | None, Field(title="Truncate Before Row Id")
    ] = None
    truncate_before_message_id: Annotated[
        str | None, Field(title="Truncate Before Message Id")
    ] = None
    confirm_truncate: Annotated[bool | None, Field(title="Confirm Truncate")] = None
    confirm_empty_truncate: Annotated[
        bool | None, Field(title="Confirm Empty Truncate")
    ] = None
    confirm_deep_truncate: Annotated[
        bool | None, Field(title="Confirm Deep Truncate")
    ] = None
    rebind_survivor_row_ids: Annotated[
        list[int] | None, Field(title="Rebind Survivor Row Ids")
    ] = None


class PromptSubmitResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    status: Literal["streaming", "queued", "steered", "redirected"] | None = None
    voice_stopped: Annotated[bool | None, Field(title="Voice Stopped")] = None
    user_row_id: Annotated[int | None, Field(title="User Row Id")] = None
    survivor_user_row_ids: Annotated[
        list[int | None] | None, Field(title="Survivor User Row Ids")
    ] = None
    survivor_row_id_map: Annotated[
        dict[str, int | None] | None, Field(title="Survivor Row Id Map")
    ] = None
    turn_isolation: Annotated[bool | None, Field(title="Turn Isolation")] = None
    admission_id: Annotated[str | None, Field(title="Admission Id")] = None
    forwarded: Annotated[bool | None, Field(title="Forwarded")] = None


class PromptSubmitStatus(
    RootModel[Literal["streaming", "queued", "steered", "redirected"]]
):
    root: Annotated[
        Literal["streaming", "queued", "steered", "redirected"],
        Field(title="PromptSubmitStatus"),
    ]


class SideAgentParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    text: Annotated[str, Field(title="Text")]


class CanonicalSubmitParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    session_id: Annotated[str, Field(title="Session Id")]
    text: Annotated[str, Field(title="Text")]
    submission_id: Annotated[str | None, Field(title="Submission Id")] = None
    input_id: Annotated[str | None, Field(title="Input Id")] = None
    queued: Annotated[bool, Field(title="Queued")] = False
    attachments: Annotated[
        list[CanonicalAttachment] | None, Field(title="Attachments")
    ] = None
    finite: Annotated[bool, Field(title="Finite")] = False
    unattended: Annotated[bool, Field(title="Unattended")] = False
    surface: Annotated[str | None, Field(title="Surface")] = None
    voice_context: Annotated[str | None, Field(title="Voice Context")] = None
    interrupted: Annotated[bool, Field(title="Interrupted")] = False
    voice_turn: Annotated[bool, Field(title="Voice Turn")] = False
    display_kind: Annotated[Literal["hidden"] | None, Field(title="Display Kind")] = (
        None
    )
    title_preview: Annotated[str | None, Field(title="Title Preview")] = None
    turn_author: CanonicalTurnAuthor | None = None
    api_text: Annotated[str | None, Field(title="Api Text")] = None
    model_override: CanonicalModelOverride | None = None
    clarify_batch: Annotated[bool, Field(title="Clarify Batch")] = False


class CanonicalSubmitResult(RootModel[AdmissionStatus | CanonicalVoiceStopped]):
    root: Annotated[
        AdmissionStatus | CanonicalVoiceStopped,
        Field(
            description="``prompt.submit``: the admission receipt, or ``{voice_stopped: true}``.",
            title="CanonicalSubmitResult",
        ),
    ]
