# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    FreeTierAckNoticeResult,
    FreeTierChallengeResult,
    FreeTierChallengeResultParams,
    FreeTierClaimNudgeParams,
    FreeTierClaimNudgeResult,
    FreeTierProvisionResult,
    FreeTierStatusResult,
)


class FreeTierCommand(StrEnum):
    ACK_NOTICE = "free_tier.ack_notice"
    CHALLENGE_RESULT = "free_tier.challenge_result"
    CLAIM_NUDGE = "free_tier.claim_nudge"
    PROVISION = "free_tier.provision"
    STATUS = "free_tier.status"


class FreeTierApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def ack_notice(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> FreeTierAckNoticeResult:
        """Mark the one-time availability notice as shown on the free-tier
        identity."""
        rpc_reply = await self._executor.execute(
            method=FreeTierCommand.ACK_NOTICE,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(FreeTierAckNoticeResult, rpc_reply)

    async def challenge_result(
        self,
        *,
        url: str,
        outcome: Literal[
            "done", "failed", "closed", "timeout", "refused", "error", "unsupported"
        ],
        profile: str | None | MISSING = MISSING,
        attempt: int | MISSING = MISSING,
        timeout: float = 30,
    ) -> FreeTierChallengeResult:
        """Report a browser window outcome for the matching pending attempt; mint
        remains authoritative."""
        rpc_reply = await self._executor.execute(
            method=FreeTierCommand.CHALLENGE_RESULT,
            params=FreeTierChallengeResultParams.from_fields(
                url=url, outcome=outcome, profile=profile, attempt=attempt
            ),
            timeout=timeout,
        )
        return decode_result(FreeTierChallengeResult, rpc_reply)

    async def claim_nudge(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        kind: Literal["trial", "connector"] | MISSING = MISSING,
        timeout: float = 30,
    ) -> FreeTierClaimNudgeResult:
        """Claim the due sign-in offer; true for exactly one caller each time an
        offer comes due."""
        rpc_reply = await self._executor.execute(
            method=FreeTierCommand.CLAIM_NUDGE,
            params=FreeTierClaimNudgeParams.from_fields(profile=profile, kind=kind),
            timeout=timeout,
        )
        return decode_result(FreeTierClaimNudgeResult, rpc_reply)

    async def provision(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> FreeTierProvisionResult:
        """Explicit retry of the free-tier identity mint when the boot bootstrap
        could not create it."""
        rpc_reply = await self._executor.execute(
            method=FreeTierCommand.PROVISION,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(FreeTierProvisionResult, rpc_reply)

    async def status(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> FreeTierStatusResult:
        """Pure read of the focused profile's free-tier identity state (no network,
        no side effects)."""
        rpc_reply = await self._executor.execute(
            method=FreeTierCommand.STATUS,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(FreeTierStatusResult, rpc_reply)
