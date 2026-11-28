# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field


class WakeControlParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None


class WakeDetectedPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    phrase: Annotated[str, Field(title="Phrase")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    start_new_session: Annotated[bool, Field(title="Start New Session")]


class WakeFeedParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    pcm: Annotated[str | None, Field(title="Pcm")] = None
    pcm_b64: Annotated[str | None, Field(title="Pcm B64")] = None
    sample_rate: Annotated[int | None, Field(title="Sample Rate")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class WakeFeedResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    reason: Annotated[str | None, Field(title="Reason")] = None
    fed: Annotated[bool, Field(title="Fed")]


class WakeInputDevice(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    selector: Annotated[int | str | None, Field(title="Selector")] = None
    name: Annotated[str | None, Field(title="Name")] = None
    error: Annotated[str | None, Field(title="Error")] = None
    max_input_channels: Annotated[int | None, Field(title="Max Input Channels")] = None
    default_samplerate: Annotated[float | None, Field(title="Default Samplerate")] = (
        None
    )
    hostapi_index: Annotated[int | None, Field(title="Hostapi Index")] = None
    hostapi: Annotated[str | None, Field(title="Hostapi")] = None


class WakePauseResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    reason: Annotated[str | None, Field(title="Reason")] = None
    paused: Annotated[bool, Field(title="Paused")]


class WakeResumeResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    reason: Annotated[str | None, Field(title="Reason")] = None
    resumed: Annotated[bool, Field(title="Resumed")]


class WakeStartParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    surface: Annotated[str | None, Field(title="Surface")] = None
    persist: Annotated[bool | None, Field(title="Persist")] = None
    client_capture: Annotated[bool | None, Field(title="Client Capture")] = None
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class WakeStartResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    started: Annotated[bool, Field(title="Started")]
    reason: Annotated[str | None, Field(title="Reason")] = None
    hint: Annotated[str | None, Field(title="Hint")] = None
    phrase: Annotated[str | None, Field(title="Phrase")] = None
    provider: Annotated[str | None, Field(title="Provider")] = None
    owner_surface: Annotated[str | None, Field(title="Owner Surface")] = None
    enabled_persisted: Annotated[bool | None, Field(title="Enabled Persisted")] = None
    capture: Annotated[str | None, Field(title="Capture")] = None
    sample_rate: Annotated[int | None, Field(title="Sample Rate")] = None
    frame_length: Annotated[int | None, Field(title="Frame Length")] = None


class WakeStatusParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    surface: Annotated[str | None, Field(title="Surface")] = None
    client_capture: Annotated[bool | None, Field(title="Client Capture")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class WakeStatusResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    listening: Annotated[bool, Field(title="Listening")]
    owned_by_caller: Annotated[bool, Field(title="Owned By Caller")]
    owner_surface: Annotated[str | None, Field(title="Owner Surface")] = None
    phrase: Annotated[str, Field(title="Phrase")]
    provider: Annotated[str, Field(title="Provider")]
    configured_surface: Annotated[str, Field(title="Configured Surface")]
    input_device: WakeInputDevice
    available: Annotated[bool, Field(title="Available")]
    hint: Annotated[str, Field(title="Hint")]
    enabled: Annotated[bool, Field(title="Enabled")]
    audio_silent: Annotated[bool, Field(title="Audio Silent")]
    capture: Annotated[str, Field(title="Capture")]
    local_input_available: Annotated[bool, Field(title="Local Input Available")]
    sample_rate: Annotated[int, Field(title="Sample Rate")]
    frame_length: Annotated[int, Field(title="Frame Length")]


class WakeStopParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    persist: Annotated[bool | None, Field(title="Persist")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class WakeStopResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    reason: Annotated[str | None, Field(title="Reason")] = None
    stopped: Annotated[bool, Field(title="Stopped")]
    disabled_persisted: Annotated[bool, Field(title="Disabled Persisted")]
