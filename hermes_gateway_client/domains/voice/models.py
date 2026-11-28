# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._model import IncomingModel, RequestParams


class VoicePartialPayload(IncomingModel):
    text: str


class VoiceRecordAction(RootModel[Literal["start", "stop"]]):
    root: Annotated[Literal["start", "stop"], Field(title="VoiceRecordAction")]


class VoiceRecordParams(RequestParams):
    action: Annotated[Literal["start", "stop"], Field(title="VoiceRecordAction")] = (
        "start"
    )
    session_id: str | None = None
    profile: str | None = None


class VoiceRecordResult(IncomingModel):
    status: Annotated[
        Literal["recording", "stopped", "busy"], Field(title="VoiceRecordStatus")
    ]
    reason: str | None = None


class VoiceRecordStatus(RootModel[Literal["recording", "stopped", "busy"]]):
    root: Annotated[
        Literal["recording", "stopped", "busy"], Field(title="VoiceRecordStatus")
    ]


class VoiceStatusPayload(IncomingModel):
    state: str


class VoiceToggleAction(RootModel[Literal["status", "on", "off", "tts"]]):
    root: Annotated[
        Literal["status", "on", "off", "tts"], Field(title="VoiceToggleAction")
    ]


class VoiceToggleParams(RequestParams):
    action: Annotated[
        Literal["status", "on", "off", "tts"], Field(title="VoiceToggleAction")
    ] = "status"
    profile: str | None = None


class VoiceToggleResult(IncomingModel):
    enabled: bool
    record_key: str
    tts: bool
    stop_hint: str | None = None
    available: bool | None = None
    audio_available: bool | None = None
    stt_available: bool | None = None
    details: str | None = None


class VoiceTranscriptPayload(IncomingModel):
    text: str | None = None
    stop_phrase: bool | None = None
    typed: bool | None = None
    no_speech_limit: bool | None = None


class VoiceTtsParams(RequestParams):
    text: str
    profile: str | None = None


class VoiceTtsResult(IncomingModel):
    status: str


class VoiceInterruptedPayload(IncomingModel):
    pass
