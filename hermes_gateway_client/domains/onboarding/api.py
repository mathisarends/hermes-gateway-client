# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    OnboardingRunStateResult,
    OnboardingSetRunParams,
    OnboardingSkipParams,
    OnboardingSkipResult,
    OnboardingStartParams,
    OnboardingStartResult,
    OnboardingStateParams,
)


class OnboardingCommand(StrEnum):
    SET_RUN = "onboarding.set_run"
    SKIP = "onboarding.skip"
    START = "onboarding.start"
    STATE = "onboarding.state"


class OnboardingApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def set_run(
        self,
        *,
        run: bool,
        mark_profile_offered: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> OnboardingRunStateResult:
        """Write onboarding.run in the root profile's config.yaml; answers the new
        state."""
        rpc_reply = await self._executor.execute(
            method=OnboardingCommand.SET_RUN,
            params=OnboardingSetRunParams.from_fields(
                run=run, mark_profile_offered=mark_profile_offered
            ),
            timeout=timeout,
        )
        return decode_result(OnboardingRunStateResult, rpc_reply)

    async def skip(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> OnboardingSkipResult:
        """Skip setup: end the session's onboarding run and close the card that
        waits."""
        rpc_reply = await self._executor.execute(
            method=OnboardingCommand.SKIP,
            params=OnboardingSkipParams.from_fields(
                session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(OnboardingSkipResult, rpc_reply)

    async def start(
        self,
        *,
        rerun: bool | MISSING = MISSING,
        fresh_launch: bool | MISSING = MISSING,
        assume_fresh: bool | MISSING = MISSING,
        facts_source: Literal["local", "remote"] | MISSING = MISSING,
        locale: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> OnboardingStartResult:
        """Open the onboarding chat in the default profile: create it, write its
        run record and play the opening."""
        rpc_reply = await self._executor.execute(
            method=OnboardingCommand.START,
            params=OnboardingStartParams.from_fields(
                rerun=rerun,
                fresh_launch=fresh_launch,
                assume_fresh=assume_fresh,
                facts_source=facts_source,
                locale=locale,
            ),
            timeout=timeout,
        )
        return decode_result(OnboardingStartResult, rpc_reply)

    async def state(
        self, *, assume_fresh: bool | MISSING = MISSING, timeout: float = 30
    ) -> OnboardingRunStateResult:
        """Whether desktop first-run onboarding is due, and the chat in progress;
        reads the root profile's config."""
        rpc_reply = await self._executor.execute(
            method=OnboardingCommand.STATE,
            params=OnboardingStateParams.from_fields(assume_fresh=assume_fresh),
            timeout=timeout,
        )
        return decode_result(OnboardingRunStateResult, rpc_reply)
