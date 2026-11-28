# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel


class VoicePartialPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    text: Annotated[str, Field(title="Text")]


class VoiceRecordAction(RootModel[Literal["start", "stop"]]):
    root: Annotated[Literal["start", "stop"], Field(title="VoiceRecordAction")]


class VoiceRecordParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    action: Annotated[Literal["start", "stop"], Field(title="VoiceRecordAction")] = (
        "start"
    )
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class VoiceRecordResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    status: Annotated[
        Literal["recording", "stopped", "busy"], Field(title="VoiceRecordStatus")
    ]
    reason: Annotated[str | None, Field(title="Reason")] = None


class VoiceRecordStatus(RootModel[Literal["recording", "stopped", "busy"]]):
    root: Annotated[
        Literal["recording", "stopped", "busy"], Field(title="VoiceRecordStatus")
    ]


class VoiceStatusPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    state: Annotated[str, Field(title="State")]


class VoiceToggleAction(RootModel[Literal["status", "on", "off", "tts"]]):
    root: Annotated[
        Literal["status", "on", "off", "tts"], Field(title="VoiceToggleAction")
    ]


class VoiceToggleParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    action: Annotated[
        Literal["status", "on", "off", "tts"], Field(title="VoiceToggleAction")
    ] = "status"
    profile: Annotated[str | None, Field(title="Profile")] = None


class VoiceToggleResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    enabled: Annotated[bool, Field(title="Enabled")]
    record_key: Annotated[str, Field(title="Record Key")]
    tts: Annotated[bool, Field(title="Tts")]
    stop_hint: Annotated[str | None, Field(title="Stop Hint")] = None
    available: Annotated[bool | None, Field(title="Available")] = None
    audio_available: Annotated[bool | None, Field(title="Audio Available")] = None
    stt_available: Annotated[bool | None, Field(title="Stt Available")] = None
    details: Annotated[str | None, Field(title="Details")] = None


class VoiceTranscriptPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    text: Annotated[str | None, Field(title="Text")] = None
    stop_phrase: Annotated[bool | None, Field(title="Stop Phrase")] = None
    typed: Annotated[bool | None, Field(title="Typed")] = None
    no_speech_limit: Annotated[bool | None, Field(title="No Speech Limit")] = None


class VoiceTtsParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    text: Annotated[str, Field(title="Text")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class VoiceTtsResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    status: Annotated[str, Field(title="Status")]


class VoiceInterruptedPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
