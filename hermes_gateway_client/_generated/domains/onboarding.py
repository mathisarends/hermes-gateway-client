# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    OnboardingRunStateResult,
    OnboardingSetRunParams,
    OnboardingSkipParams,
    OnboardingSkipResult,
    OnboardingStartParams,
    OnboardingStartResult,
    OnboardingStateParams,
)
from hermes_gateway_client.rpc import RpcNamespace


class OnboardingAPI(RpcNamespace):
    async def set_run(
        self, params: OnboardingSetRunParams, *, timeout: float = 30
    ) -> OnboardingRunStateResult:
        """Write onboarding.run in the root profile's config.yaml; answers the new
        state."""
        return await self._call(
            "onboarding.set_run", params, OnboardingRunStateResult, timeout=timeout
        )

    async def skip(
        self, params: OnboardingSkipParams, *, timeout: float = 30
    ) -> OnboardingSkipResult:
        """Skip setup: end the session's onboarding run and close the card that
        waits."""
        return await self._call(
            "onboarding.skip", params, OnboardingSkipResult, timeout=timeout
        )

    async def start(
        self, params: OnboardingStartParams | None = None, *, timeout: float = 30
    ) -> OnboardingStartResult:
        """Open the onboarding chat in the default profile: create it, write its
        run record and play the opening."""
        return await self._call(
            "onboarding.start", params, OnboardingStartResult, timeout=timeout
        )

    async def state(
        self, params: OnboardingStateParams | None = None, *, timeout: float = 30
    ) -> OnboardingRunStateResult:
        """Whether desktop first-run onboarding is due, and the chat in progress;
        reads the root profile's config."""
        return await self._call(
            "onboarding.state", params, OnboardingRunStateResult, timeout=timeout
        )
