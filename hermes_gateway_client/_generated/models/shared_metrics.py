# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field

from ._missing import MISSING


class SharedMetricsConsentResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    enabled: Annotated[bool, Field(title="Enabled")]
    send: Annotated[bool, Field(title="Send")]
    decided: Annotated[bool, Field(title="Decided")]
    reask: Annotated[bool, Field(title="Reask")] = False


class SharedMetricsDesktopActionDay(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    action: Annotated[str, Field(title="Action")]
    via: Annotated[Literal["click", "menu", "palette", "shortcut"], Field(title="Via")]
    count: Annotated[int, Field(title="Count")]


class SharedMetricsDesktopDailyResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    recorded: Annotated[bool, Field(title="Recorded")]


class SharedMetricsDesktopDislikeParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    signal: Annotated[str, Field(title="Signal")]
    target: Annotated[str, Field(title="Target")] = ""
    setting: Annotated[str | None, Field(title="Setting")] = None


class SharedMetricsDesktopFeatureUseParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    area: Annotated[str, Field(title="Area")]


class SharedMetricsDesktopFrictionParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    kind: Annotated[str, Field(title="Kind")]
    detail: Annotated[str, Field(title="Detail")]


class SharedMetricsDesktopLongFrameCount(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    bucket: Annotated[
        Literal["50ms_to_100ms", "100ms_to_250ms", "250ms_to_1s", "1s_to_5s", "gte_5s"],
        Field(title="Bucket"),
    ]
    count: Annotated[int, Field(title="Count")]


class SharedMetricsDesktopLongFramesParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    day: Annotated[str, Field(title="Day")]
    frames: Annotated[
        list[SharedMetricsDesktopLongFrameCount] | MISSING, Field(title="Frames")
    ] = MISSING
    visible_ms: Annotated[float, Field(title="Visible Ms")] = 0


class SharedMetricsDesktopModeDay(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    mode: Annotated[Literal["bots", "sessions"], Field(title="Mode")]
    active_ms: Annotated[float, Field(title="Active Ms")] = 0
    messages_sent: Annotated[int, Field(title="Messages Sent")] = 0


class SharedMetricsDesktopOnboardingParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    step: Annotated[str, Field(title="Step")]
    event: Annotated[str, Field(title="Event")]


class SharedMetricsSetParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    enabled: Annotated[bool, Field(title="Enabled")]
    send: Annotated[bool, Field(title="Send")] = False
    first_run: Annotated[bool, Field(title="First Run")] = False


class SharedMetricsSlashCommandParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    command: Annotated[str, Field(title="Command")]
    session_id: Annotated[str | None, Field(title="Session Id")] = None


class SharedMetricsSlashCommandResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]


class SharedMetricsStartupLatencyParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    elapsed_ms: Annotated[float, Field(title="Elapsed Ms")]
    surface: Annotated[
        Literal["desktop_attach", "tui"] | None, Field(title="Surface")
    ] = None
    launch_id: Annotated[str | None, Field(title="Launch Id")] = None


class SharedMetricsStartupLatencyResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]


class SharedMetricsUpdateRunParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    outcome: Annotated[str, Field(title="Outcome")]
    failed_stage: Annotated[str | None, Field(title="Failed Stage")] = None
    mechanism: Annotated[str | None, Field(title="Mechanism")] = None
    duration_ms: Annotated[float | None, Field(title="Duration Ms")] = None
    from_commit_date: Annotated[float | None, Field(title="From Commit Date")] = None


class SharedMetricsUpdateRunResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]


class SharedMetricsDesktopDailyParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    day: Annotated[str, Field(title="Day")]
    bot_count: Annotated[int, Field(title="Bot Count")] = 0
    modes: Annotated[
        list[SharedMetricsDesktopModeDay] | MISSING, Field(title="Modes")
    ] = MISSING
    actions: Annotated[
        list[SharedMetricsDesktopActionDay] | MISSING, Field(title="Actions")
    ] = MISSING
