# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import OkResult, ProfileParams
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    SharedMetricsConsentResult,
    SharedMetricsDesktopActionDay,
    SharedMetricsDesktopDailyParams,
    SharedMetricsDesktopDailyResult,
    SharedMetricsDesktopDislikeParams,
    SharedMetricsDesktopFeatureUseParams,
    SharedMetricsDesktopFrictionParams,
    SharedMetricsDesktopLongFrameCount,
    SharedMetricsDesktopLongFramesParams,
    SharedMetricsDesktopModeDay,
    SharedMetricsDesktopOnboardingParams,
    SharedMetricsSetParams,
    SharedMetricsSlashCommandParams,
    SharedMetricsSlashCommandResult,
    SharedMetricsStartupLatencyParams,
    SharedMetricsStartupLatencyResult,
    SharedMetricsUpdateRunParams,
    SharedMetricsUpdateRunResult,
)


class SharedMetricsCommand(StrEnum):
    DESKTOP_DAILY = "shared_metrics.desktop_daily"
    DESKTOP_DISLIKE = "shared_metrics.desktop_dislike"
    DESKTOP_FEATURE_USE = "shared_metrics.desktop_feature_use"
    DESKTOP_FRICTION = "shared_metrics.desktop_friction"
    DESKTOP_LONG_FRAMES = "shared_metrics.desktop_long_frames"
    DESKTOP_ONBOARDING = "shared_metrics.desktop_onboarding"
    SET = "shared_metrics.set"
    SLASH_COMMAND = "shared_metrics.slash_command"
    STARTUP_LATENCY = "shared_metrics.startup_latency"
    STATUS = "shared_metrics.status"
    UPDATE_RUN = "shared_metrics.update_run"


class SharedMetricsApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def desktop_daily(
        self,
        *,
        day: str,
        profile: str | None | MISSING = MISSING,
        bot_count: int | MISSING = MISSING,
        modes: list[SharedMetricsDesktopModeDay] | MISSING = MISSING,
        actions: list[SharedMetricsDesktopActionDay] | MISSING = MISSING,
        timeout: float = 30,
    ) -> SharedMetricsDesktopDailyResult:
        """Record one finished Desktop day (mode use + button presses);
        recorded=false keeps it for a retry."""
        rpc_reply = await self._executor.execute(
            method=SharedMetricsCommand.DESKTOP_DAILY,
            params=SharedMetricsDesktopDailyParams.from_fields(
                day=day,
                profile=profile,
                bot_count=bot_count,
                modes=modes,
                actions=actions,
            ),
            timeout=timeout,
        )
        return decode_result(SharedMetricsDesktopDailyResult, rpc_reply)

    async def desktop_dislike(
        self,
        *,
        signal: str,
        profile: str | None | MISSING = MISSING,
        target: str | MISSING = MISSING,
        setting: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> OkResult:
        """Count one Desktop dislike signal (fire-and-forget; capped per signal per
        day; a no-op unless on)."""
        rpc_reply = await self._executor.execute(
            method=SharedMetricsCommand.DESKTOP_DISLIKE,
            params=SharedMetricsDesktopDislikeParams.from_fields(
                signal=signal, profile=profile, target=target, setting=setting
            ),
            timeout=timeout,
        )
        return decode_result(OkResult, rpc_reply)

    async def desktop_feature_use(
        self, *, area: str, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> OkResult:
        """Count one Desktop area used today (fire-and-forget; once per area per
        UTC day; a no-op unless on)."""
        rpc_reply = await self._executor.execute(
            method=SharedMetricsCommand.DESKTOP_FEATURE_USE,
            params=SharedMetricsDesktopFeatureUseParams.from_fields(
                area=area, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(OkResult, rpc_reply)

    async def desktop_friction(
        self,
        *,
        kind: str,
        detail: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> OkResult:
        """Count one Desktop friction event (fire-and-forget; capped per day; a no-
        op unless on)."""
        rpc_reply = await self._executor.execute(
            method=SharedMetricsCommand.DESKTOP_FRICTION,
            params=SharedMetricsDesktopFrictionParams.from_fields(
                kind=kind, detail=detail, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(OkResult, rpc_reply)

    async def desktop_long_frames(
        self,
        *,
        day: str,
        profile: str | None | MISSING = MISSING,
        frames: list[SharedMetricsDesktopLongFrameCount] | MISSING = MISSING,
        visible_ms: float | MISSING = MISSING,
        timeout: float = 30,
    ) -> SharedMetricsDesktopDailyResult:
        """Record one finished Desktop day's long-frame histogram (uncapped);
        recorded=false keeps it for a retry."""
        rpc_reply = await self._executor.execute(
            method=SharedMetricsCommand.DESKTOP_LONG_FRAMES,
            params=SharedMetricsDesktopLongFramesParams.from_fields(
                day=day, profile=profile, frames=frames, visible_ms=visible_ms
            ),
            timeout=timeout,
        )
        return decode_result(SharedMetricsDesktopDailyResult, rpc_reply)

    async def desktop_onboarding(
        self,
        *,
        step: str,
        event: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> OkResult:
        """Count one Desktop first-run step transition (fire-and-forget; once per
        step+event; a no-op unless on)."""
        rpc_reply = await self._executor.execute(
            method=SharedMetricsCommand.DESKTOP_ONBOARDING,
            params=SharedMetricsDesktopOnboardingParams.from_fields(
                step=step, event=event, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(OkResult, rpc_reply)

    async def set(
        self,
        *,
        enabled: bool,
        profile: str | None | MISSING = MISSING,
        send: bool | MISSING = MISSING,
        first_run: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> SharedMetricsConsentResult:
        """Write both shared-metrics opt-ins at once (send requires collection) and
        reconcile consent windows."""
        rpc_reply = await self._executor.execute(
            method=SharedMetricsCommand.SET,
            params=SharedMetricsSetParams.from_fields(
                enabled=enabled, profile=profile, send=send, first_run=first_run
            ),
            timeout=timeout,
        )
        return decode_result(SharedMetricsConsentResult, rpc_reply)

    async def slash_command(
        self,
        *,
        command: str,
        profile: str | None | MISSING = MISSING,
        session_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SharedMetricsSlashCommandResult:
        """Count one user-typed slash command (fire-and-forget; a no-op unless
        shared metrics are on)."""
        rpc_reply = await self._executor.execute(
            method=SharedMetricsCommand.SLASH_COMMAND,
            params=SharedMetricsSlashCommandParams.from_fields(
                command=command, profile=profile, session_id=session_id
            ),
            timeout=timeout,
        )
        return decode_result(SharedMetricsSlashCommandResult, rpc_reply)

    async def startup_latency(
        self,
        *,
        elapsed_ms: float,
        profile: str | None | MISSING = MISSING,
        surface: Literal["desktop_attach", "tui"] | None | MISSING = MISSING,
        launch_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SharedMetricsStartupLatencyResult:
        """Record one client launch-to-ready latency (fire-and-forget; a no-op
        unless shared metrics are on)."""
        rpc_reply = await self._executor.execute(
            method=SharedMetricsCommand.STARTUP_LATENCY,
            params=SharedMetricsStartupLatencyParams.from_fields(
                elapsed_ms=elapsed_ms,
                profile=profile,
                surface=surface,
                launch_id=launch_id,
            ),
            timeout=timeout,
        )
        return decode_result(SharedMetricsStartupLatencyResult, rpc_reply)

    async def status(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> SharedMetricsConsentResult:
        """Pure read of the focused profile's shared-metrics opt-ins (collection,
        upload, answered)."""
        rpc_reply = await self._executor.execute(
            method=SharedMetricsCommand.STATUS,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(SharedMetricsConsentResult, rpc_reply)

    async def update_run(
        self,
        *,
        outcome: str,
        profile: str | None | MISSING = MISSING,
        failed_stage: str | None | MISSING = MISSING,
        mechanism: str | None | MISSING = MISSING,
        duration_ms: float | None | MISSING = MISSING,
        from_commit_date: float | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SharedMetricsUpdateRunResult:
        """Count one Desktop packaged self-update outcome (fire-and-forget; a no-op
        unless shared metrics are on)."""
        rpc_reply = await self._executor.execute(
            method=SharedMetricsCommand.UPDATE_RUN,
            params=SharedMetricsUpdateRunParams.from_fields(
                outcome=outcome,
                profile=profile,
                failed_stage=failed_stage,
                mechanism=mechanism,
                duration_ms=duration_ms,
                from_commit_date=from_commit_date,
            ),
            timeout=timeout,
        )
        return decode_result(SharedMetricsUpdateRunResult, rpc_reply)
