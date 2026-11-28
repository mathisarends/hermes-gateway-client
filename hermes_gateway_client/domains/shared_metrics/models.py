# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams


class SharedMetricsConsentResult(IncomingModel):
    enabled: bool
    send: bool
    decided: bool
    reask: bool = False


class SharedMetricsDesktopActionDay(BaseModel):
    model_config = ConfigDict(extra="forbid")
    action: str
    via: Literal["click", "menu", "palette", "shortcut"]
    count: int


class SharedMetricsDesktopDailyResult(IncomingModel):
    recorded: bool


class SharedMetricsDesktopDislikeParams(RequestParams):
    profile: str | None = None
    signal: str
    target: str = ""
    setting: str | None = None


class SharedMetricsDesktopFeatureUseParams(RequestParams):
    profile: str | None = None
    area: str


class SharedMetricsDesktopFrictionParams(RequestParams):
    profile: str | None = None
    kind: str
    detail: str


class SharedMetricsDesktopLongFrameCount(BaseModel):
    model_config = ConfigDict(extra="forbid")
    bucket: Literal[
        "50ms_to_100ms", "100ms_to_250ms", "250ms_to_1s", "1s_to_5s", "gte_5s"
    ]
    count: int


class SharedMetricsDesktopLongFramesParams(RequestParams):
    profile: str | None = None
    day: str
    frames: Annotated[
        list[SharedMetricsDesktopLongFrameCount] | MISSING, Field(title="Frames")
    ] = MISSING
    visible_ms: float = 0


class SharedMetricsDesktopModeDay(BaseModel):
    model_config = ConfigDict(extra="forbid")
    mode: Literal["bots", "sessions"]
    active_ms: float = 0
    messages_sent: int = 0


class SharedMetricsDesktopOnboardingParams(RequestParams):
    profile: str | None = None
    step: str
    event: str


class SharedMetricsSetParams(RequestParams):
    profile: str | None = None
    enabled: bool
    send: bool = False
    first_run: bool = False


class SharedMetricsSlashCommandParams(RequestParams):
    profile: str | None = None
    command: str
    session_id: str | None = None


class SharedMetricsSlashCommandResult(IncomingModel):
    ok: bool


class SharedMetricsStartupLatencyParams(RequestParams):
    profile: str | None = None
    elapsed_ms: float
    surface: Literal["desktop_attach", "tui"] | None = None
    launch_id: str | None = None


class SharedMetricsStartupLatencyResult(IncomingModel):
    ok: bool


class SharedMetricsUpdateRunParams(RequestParams):
    profile: str | None = None
    outcome: str
    failed_stage: str | None = None
    mechanism: str | None = None
    duration_ms: float | None = None
    from_commit_date: float | None = None


class SharedMetricsUpdateRunResult(IncomingModel):
    ok: bool


class SharedMetricsDesktopDailyParams(RequestParams):
    profile: str | None = None
    day: str
    bot_count: int = 0
    modes: Annotated[
        list[SharedMetricsDesktopModeDay] | MISSING, Field(title="Modes")
    ] = MISSING
    actions: Annotated[
        list[SharedMetricsDesktopActionDay] | MISSING, Field(title="Actions")
    ] = MISSING
