# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import OkResult, ProfileParams
from hermes_gateway_client.rpc import RpcNamespace

from .models import (
    SharedMetricsConsentResult,
    SharedMetricsDesktopDailyParams,
    SharedMetricsDesktopDailyResult,
    SharedMetricsDesktopDislikeParams,
    SharedMetricsDesktopFeatureUseParams,
    SharedMetricsDesktopFrictionParams,
    SharedMetricsDesktopLongFramesParams,
    SharedMetricsDesktopOnboardingParams,
    SharedMetricsSetParams,
    SharedMetricsSlashCommandParams,
    SharedMetricsSlashCommandResult,
    SharedMetricsStartupLatencyParams,
    SharedMetricsStartupLatencyResult,
    SharedMetricsUpdateRunParams,
    SharedMetricsUpdateRunResult,
)


class SharedMetricsApi(RpcNamespace):
    async def desktop_daily(
        self, params: SharedMetricsDesktopDailyParams, *, timeout: float = 30
    ) -> SharedMetricsDesktopDailyResult:
        """Record one finished Desktop day (mode use + button presses);
        recorded=false keeps it for a retry."""
        return await self._call(
            "shared_metrics.desktop_daily",
            params,
            SharedMetricsDesktopDailyResult,
            timeout=timeout,
        )

    async def desktop_dislike(
        self, params: SharedMetricsDesktopDislikeParams, *, timeout: float = 30
    ) -> OkResult:
        """Count one Desktop dislike signal (fire-and-forget; capped per signal per
        day; a no-op unless on)."""
        return await self._call(
            "shared_metrics.desktop_dislike", params, OkResult, timeout=timeout
        )

    async def desktop_feature_use(
        self, params: SharedMetricsDesktopFeatureUseParams, *, timeout: float = 30
    ) -> OkResult:
        """Count one Desktop area used today (fire-and-forget; once per area per
        UTC day; a no-op unless on)."""
        return await self._call(
            "shared_metrics.desktop_feature_use", params, OkResult, timeout=timeout
        )

    async def desktop_friction(
        self, params: SharedMetricsDesktopFrictionParams, *, timeout: float = 30
    ) -> OkResult:
        """Count one Desktop friction event (fire-and-forget; capped per day; a no-
        op unless on)."""
        return await self._call(
            "shared_metrics.desktop_friction", params, OkResult, timeout=timeout
        )

    async def desktop_long_frames(
        self, params: SharedMetricsDesktopLongFramesParams, *, timeout: float = 30
    ) -> SharedMetricsDesktopDailyResult:
        """Record one finished Desktop day's long-frame histogram (uncapped);
        recorded=false keeps it for a retry."""
        return await self._call(
            "shared_metrics.desktop_long_frames",
            params,
            SharedMetricsDesktopDailyResult,
            timeout=timeout,
        )

    async def desktop_onboarding(
        self, params: SharedMetricsDesktopOnboardingParams, *, timeout: float = 30
    ) -> OkResult:
        """Count one Desktop first-run step transition (fire-and-forget; once per
        step+event; a no-op unless on)."""
        return await self._call(
            "shared_metrics.desktop_onboarding", params, OkResult, timeout=timeout
        )

    async def set(
        self, params: SharedMetricsSetParams, *, timeout: float = 30
    ) -> SharedMetricsConsentResult:
        """Write both shared-metrics opt-ins at once (send requires collection) and
        reconcile consent windows."""
        return await self._call(
            "shared_metrics.set", params, SharedMetricsConsentResult, timeout=timeout
        )

    async def slash_command(
        self, params: SharedMetricsSlashCommandParams, *, timeout: float = 30
    ) -> SharedMetricsSlashCommandResult:
        """Count one user-typed slash command (fire-and-forget; a no-op unless
        shared metrics are on)."""
        return await self._call(
            "shared_metrics.slash_command",
            params,
            SharedMetricsSlashCommandResult,
            timeout=timeout,
        )

    async def startup_latency(
        self, params: SharedMetricsStartupLatencyParams, *, timeout: float = 30
    ) -> SharedMetricsStartupLatencyResult:
        """Record one client launch-to-ready latency (fire-and-forget; a no-op
        unless shared metrics are on)."""
        return await self._call(
            "shared_metrics.startup_latency",
            params,
            SharedMetricsStartupLatencyResult,
            timeout=timeout,
        )

    async def status(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> SharedMetricsConsentResult:
        """Pure read of the focused profile's shared-metrics opt-ins (collection,
        upload, answered)."""
        return await self._call(
            "shared_metrics.status", params, SharedMetricsConsentResult, timeout=timeout
        )

    async def update_run(
        self, params: SharedMetricsUpdateRunParams, *, timeout: float = 30
    ) -> SharedMetricsUpdateRunResult:
        """Count one Desktop packaged self-update outcome (fire-and-forget; a no-op
        unless shared metrics are on)."""
        return await self._call(
            "shared_metrics.update_run",
            params,
            SharedMetricsUpdateRunResult,
            timeout=timeout,
        )
