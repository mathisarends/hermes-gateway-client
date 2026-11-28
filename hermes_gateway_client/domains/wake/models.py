# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from hermes_gateway_client._model import IncomingModel, RequestParams


class WakeControlParams(RequestParams):
    profile: str | None = None


class WakeDetectedPayload(IncomingModel):
    phrase: str
    profile: str | None = None
    start_new_session: bool


class WakeFeedParams(RequestParams):
    pcm: str | None = None
    pcm_b64: str | None = None
    sample_rate: int | None = None
    profile: str | None = None


class WakeFeedResult(IncomingModel):
    reason: str | None = None
    fed: bool


class WakeInputDevice(IncomingModel):
    selector: int | str | None = None
    name: str | None = None
    error: str | None = None
    max_input_channels: int | None = None
    default_samplerate: float | None = None
    hostapi_index: int | None = None
    hostapi: str | None = None


class WakePauseResult(IncomingModel):
    reason: str | None = None
    paused: bool


class WakeResumeResult(IncomingModel):
    reason: str | None = None
    resumed: bool


class WakeStartParams(RequestParams):
    surface: str | None = None
    persist: bool | None = None
    client_capture: bool | None = None
    session_id: str | None = None
    profile: str | None = None


class WakeStartResult(IncomingModel):
    started: bool
    reason: str | None = None
    hint: str | None = None
    phrase: str | None = None
    provider: str | None = None
    owner_surface: str | None = None
    enabled_persisted: bool | None = None
    capture: str | None = None
    sample_rate: int | None = None
    frame_length: int | None = None


class WakeStatusParams(RequestParams):
    surface: str | None = None
    client_capture: bool | None = None
    profile: str | None = None


class WakeStatusResult(IncomingModel):
    listening: bool
    owned_by_caller: bool
    owner_surface: str | None = None
    phrase: str
    provider: str
    configured_surface: str
    input_device: WakeInputDevice
    available: bool
    hint: str
    enabled: bool
    audio_silent: bool
    capture: str
    local_input_available: bool
    sample_rate: int
    frame_length: int


class WakeStopParams(RequestParams):
    persist: bool | None = None
    profile: str | None = None


class WakeStopResult(IncomingModel):
    reason: str | None = None
    stopped: bool
    disabled_persisted: bool
