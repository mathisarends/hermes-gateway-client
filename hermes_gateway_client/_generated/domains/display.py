# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class DisplayAPI(Namespace):
    async def install(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.DisplayInstallResult:
        return cast(
            models.DisplayInstallResult,
            await self._invoke("display.install", params, timeout),
        )

    async def lease_acquire(
        self, params: models.DisplayLeaseAcquireParams, *, timeout: float = 30
    ) -> models.DisplayLeaseResult:
        return cast(
            models.DisplayLeaseResult,
            await self._invoke("display.lease.acquire", params, timeout),
        )

    async def lease_release(
        self, params: models.DisplayLeaseReleaseParams, *, timeout: float = 30
    ) -> models.DisplayLeaseResult:
        return cast(
            models.DisplayLeaseResult,
            await self._invoke("display.lease.release", params, timeout),
        )

    async def observe(
        self, params: models.DisplayObserveParams, *, timeout: float = 30
    ) -> models.DisplayObserveResult:
        return cast(
            models.DisplayObserveResult,
            await self._invoke("display.observe", params, timeout),
        )

    async def start(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.DisplayStatus:
        return cast(
            models.DisplayStatus, await self._invoke("display.start", params, timeout)
        )

    async def status(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.DisplayStatus:
        return cast(
            models.DisplayStatus, await self._invoke("display.status", params, timeout)
        )

    async def stop(
        self, params: models.DisplayStopParams, *, timeout: float = 30
    ) -> models.DisplayStopResult:
        return cast(
            models.DisplayStopResult,
            await self._invoke("display.stop", params, timeout),
        )

    async def switchSandboxImage(
        self, params: models.DisplaySwitchSandboxImageParams, *, timeout: float = 30
    ) -> models.DisplaySwitchSandboxImageResult:
        return cast(
            models.DisplaySwitchSandboxImageResult,
            await self._invoke("display.switchSandboxImage", params, timeout),
        )

    async def thumbnail(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.DisplayThumbnailResult:
        return cast(
            models.DisplayThumbnailResult,
            await self._invoke("display.thumbnail", params, timeout),
        )
