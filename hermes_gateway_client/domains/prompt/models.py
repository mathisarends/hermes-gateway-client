# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from hermes_gateway_client._model import IncomingModel, RequestParams
from hermes_gateway_client.domains.models import (
    AdmissionStatus,
    CanonicalSessionRef,
    CanonicalVoiceStopped,
)


class CanonicalAttachment(BaseModel):
    model_config = ConfigDict(extra="forbid")
    path: str
    mime: str


class CanonicalModelOverride(BaseModel):
    model_config = ConfigDict(extra="forbid")
    model: str
    provider: str | None = None
    reasoning: str | None = None


class CanonicalReplaceQueuedParams(RequestParams):
    profile: str | None = None
    session_id: str
    admission_id: str
    submission_id: str
    text: str
    attachments: Annotated[
        list[CanonicalAttachment] | None, Field(title="Attachments")
    ] = None
    display_kind: Literal["hidden"] | None = None
    title_preview: str | None = None


class CanonicalSteerQueuedParams(RequestParams):
    profile: str | None = None
    session_id: str
    admission_id: str


class CanonicalTurnAuthor(BaseModel):
    model_config = ConfigDict(extra="forbid")
    id: str | None = None
    name: str | None = None
    is_bot: bool = False
    origin: str | None = None


class PromptCancelParams(RequestParams):
    session_id: str
    admission_id: str


class PromptReceiptParams(RequestParams):
    session_id: str
    admission_id: str
    include_result: bool | None = None


class PromptReceiptResult(IncomingModel):
    admission_id: str
    ref: CanonicalSessionRef
    sequence: int
    status: Literal["queued", "started", "unknown", "terminal"]
    outcome: str | None
    authority_epoch: int
    execution_generation: int | None
    result: Any = None
    usage: Annotated[dict[str, Any] | None, Field(title="Usage")] = None


class PromptResolveUnknownParams(RequestParams):
    session_id: str
    admission_id: str
    execution_generation: int


class PromptSubmitParams(RequestParams):
    session_id: str
    profile: str | None = None
    text: Any = ""
    display_kind: str | None = None
    interrupted: bool | None = None
    queued: bool | None = None
    surface: str | None = None
    voice_context: str | None = None
    voice_turn: bool | None = None
    title_preview: str | None = None
    truncate_before_user_ordinal: int | None = None
    truncate_before_row_id: int | None = None
    truncate_before_message_id: str | None = None
    confirm_truncate: bool | None = None
    confirm_empty_truncate: bool | None = None
    confirm_deep_truncate: bool | None = None
    rebind_survivor_row_ids: Annotated[
        list[int] | None, Field(title="Rebind Survivor Row Ids")
    ] = None


class PromptSubmitResult(IncomingModel):
    status: Literal["streaming", "queued", "steered", "redirected"] | None = None
    voice_stopped: bool | None = None
    user_row_id: int | None = None
    survivor_user_row_ids: Annotated[
        list[int | None] | None, Field(title="Survivor User Row Ids")
    ] = None
    survivor_row_id_map: Annotated[
        dict[str, int | None] | None, Field(title="Survivor Row Id Map")
    ] = None
    turn_isolation: bool | None = None
    admission_id: str | None = None
    forwarded: bool | None = None


class PromptSubmitStatus(
    RootModel[Literal["streaming", "queued", "steered", "redirected"]]
):
    root: Annotated[
        Literal["streaming", "queued", "steered", "redirected"],
        Field(title="PromptSubmitStatus"),
    ]


class SideAgentParams(RequestParams):
    session_id: str
    profile: str | None = None
    text: str


class CanonicalSubmitParams(RequestParams):
    profile: str | None = None
    session_id: str
    text: str
    submission_id: str | None = None
    input_id: str | None = None
    queued: bool = False
    attachments: Annotated[
        list[CanonicalAttachment] | None, Field(title="Attachments")
    ] = None
    finite: bool = False
    unattended: bool = False
    surface: str | None = None
    voice_context: str | None = None
    interrupted: bool = False
    voice_turn: bool = False
    display_kind: Literal["hidden"] | None = None
    title_preview: str | None = None
    turn_author: CanonicalTurnAuthor | None = None
    api_text: str | None = None
    model_override: CanonicalModelOverride | None = None
    clarify_batch: bool = False


class CanonicalSubmitResult(RootModel[AdmissionStatus | CanonicalVoiceStopped]):
    root: Annotated[
        AdmissionStatus | CanonicalVoiceStopped,
        Field(
            description="``prompt.submit``: the admission receipt, or ``{voice_stopped: true}``.",
            title="CanonicalSubmitResult",
        ),
    ]
