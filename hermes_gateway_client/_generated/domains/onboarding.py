# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class OnboardingAPI(Namespace):
    async def set_run(
        self, params: models.OnboardingSetRunParams, *, timeout: float = 30
    ) -> models.OnboardingRunStateResult:
        return cast(
            models.OnboardingRunStateResult,
            await self._invoke("onboarding.set_run", params, timeout),
        )

    async def skip(
        self, params: models.OnboardingSkipParams, *, timeout: float = 30
    ) -> models.OnboardingSkipResult:
        return cast(
            models.OnboardingSkipResult,
            await self._invoke("onboarding.skip", params, timeout),
        )

    async def start(
        self, params: models.OnboardingStartParams, *, timeout: float = 30
    ) -> models.OnboardingStartResult:
        return cast(
            models.OnboardingStartResult,
            await self._invoke("onboarding.start", params, timeout),
        )

    async def state(
        self, params: models.OnboardingStateParams, *, timeout: float = 30
    ) -> models.OnboardingRunStateResult:
        return cast(
            models.OnboardingRunStateResult,
            await self._invoke("onboarding.state", params, timeout),
        )
