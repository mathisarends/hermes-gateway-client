# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class WakeAPI(Namespace):
    async def feed(
        self, params: models.WakeFeedParams, *, timeout: float = 30
    ) -> models.WakeFeedResult:
        return cast(
            models.WakeFeedResult, await self._invoke("wake.feed", params, timeout)
        )

    async def pause(
        self, params: models.WakeControlParams, *, timeout: float = 30
    ) -> models.WakePauseResult:
        return cast(
            models.WakePauseResult, await self._invoke("wake.pause", params, timeout)
        )

    async def resume(
        self, params: models.WakeControlParams, *, timeout: float = 30
    ) -> models.WakeResumeResult:
        return cast(
            models.WakeResumeResult, await self._invoke("wake.resume", params, timeout)
        )

    async def start(
        self, params: models.WakeStartParams, *, timeout: float = 30
    ) -> models.WakeStartResult:
        return cast(
            models.WakeStartResult, await self._invoke("wake.start", params, timeout)
        )

    async def status(
        self, params: models.WakeStatusParams, *, timeout: float = 30
    ) -> models.WakeStatusResult:
        return cast(
            models.WakeStatusResult, await self._invoke("wake.status", params, timeout)
        )

    async def stop(
        self, params: models.WakeStopParams, *, timeout: float = 30
    ) -> models.WakeStopResult:
        return cast(
            models.WakeStopResult, await self._invoke("wake.stop", params, timeout)
        )
