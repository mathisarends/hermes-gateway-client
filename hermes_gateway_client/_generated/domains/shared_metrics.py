# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class SharedMetricsAPI(Namespace):
    async def desktop_daily(
        self, params: models.SharedMetricsDesktopDailyParams, *, timeout: float = 30
    ) -> models.SharedMetricsDesktopDailyResult:
        return cast(
            models.SharedMetricsDesktopDailyResult,
            await self._invoke("shared_metrics.desktop_daily", params, timeout),
        )

    async def desktop_dislike(
        self, params: models.SharedMetricsDesktopDislikeParams, *, timeout: float = 30
    ) -> models.OkResult:
        return cast(
            models.OkResult,
            await self._invoke("shared_metrics.desktop_dislike", params, timeout),
        )

    async def desktop_feature_use(
        self,
        params: models.SharedMetricsDesktopFeatureUseParams,
        *,
        timeout: float = 30,
    ) -> models.OkResult:
        return cast(
            models.OkResult,
            await self._invoke("shared_metrics.desktop_feature_use", params, timeout),
        )

    async def desktop_friction(
        self, params: models.SharedMetricsDesktopFrictionParams, *, timeout: float = 30
    ) -> models.OkResult:
        return cast(
            models.OkResult,
            await self._invoke("shared_metrics.desktop_friction", params, timeout),
        )

    async def desktop_long_frames(
        self,
        params: models.SharedMetricsDesktopLongFramesParams,
        *,
        timeout: float = 30,
    ) -> models.SharedMetricsDesktopDailyResult:
        return cast(
            models.SharedMetricsDesktopDailyResult,
            await self._invoke("shared_metrics.desktop_long_frames", params, timeout),
        )

    async def desktop_onboarding(
        self,
        params: models.SharedMetricsDesktopOnboardingParams,
        *,
        timeout: float = 30,
    ) -> models.OkResult:
        return cast(
            models.OkResult,
            await self._invoke("shared_metrics.desktop_onboarding", params, timeout),
        )

    async def set(
        self, params: models.SharedMetricsSetParams, *, timeout: float = 30
    ) -> models.SharedMetricsConsentResult:
        return cast(
            models.SharedMetricsConsentResult,
            await self._invoke("shared_metrics.set", params, timeout),
        )

    async def slash_command(
        self, params: models.SharedMetricsSlashCommandParams, *, timeout: float = 30
    ) -> models.SharedMetricsSlashCommandResult:
        return cast(
            models.SharedMetricsSlashCommandResult,
            await self._invoke("shared_metrics.slash_command", params, timeout),
        )

    async def startup_latency(
        self, params: models.SharedMetricsStartupLatencyParams, *, timeout: float = 30
    ) -> models.SharedMetricsStartupLatencyResult:
        return cast(
            models.SharedMetricsStartupLatencyResult,
            await self._invoke("shared_metrics.startup_latency", params, timeout),
        )

    async def status(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.SharedMetricsConsentResult:
        return cast(
            models.SharedMetricsConsentResult,
            await self._invoke("shared_metrics.status", params, timeout),
        )

    async def update_run(
        self, params: models.SharedMetricsUpdateRunParams, *, timeout: float = 30
    ) -> models.SharedMetricsUpdateRunResult:
        return cast(
            models.SharedMetricsUpdateRunResult,
            await self._invoke("shared_metrics.update_run", params, timeout),
        )
