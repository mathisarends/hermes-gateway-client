# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcNamespace

from .models import (
    FreeTierAckNoticeResult,
    FreeTierChallengeResult,
    FreeTierChallengeResultParams,
    FreeTierClaimNudgeParams,
    FreeTierClaimNudgeResult,
    FreeTierProvisionResult,
    FreeTierStatusResult,
)


class FreeTierApi(RpcNamespace):
    async def ack_notice(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> FreeTierAckNoticeResult:
        """Mark the one-time availability notice as shown on the free-tier
        identity."""
        return await self._call(
            "free_tier.ack_notice", params, FreeTierAckNoticeResult, timeout=timeout
        )

    async def challenge_result(
        self, params: FreeTierChallengeResultParams, *, timeout: float = 30
    ) -> FreeTierChallengeResult:
        """Report a browser window outcome for the matching pending attempt; mint
        remains authoritative."""
        return await self._call(
            "free_tier.challenge_result",
            params,
            FreeTierChallengeResult,
            timeout=timeout,
        )

    async def claim_nudge(
        self, params: FreeTierClaimNudgeParams | None = None, *, timeout: float = 30
    ) -> FreeTierClaimNudgeResult:
        """Claim the due sign-in offer; true for exactly one caller each time an
        offer comes due."""
        return await self._call(
            "free_tier.claim_nudge", params, FreeTierClaimNudgeResult, timeout=timeout
        )

    async def provision(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> FreeTierProvisionResult:
        """Explicit retry of the free-tier identity mint when the boot bootstrap
        could not create it."""
        return await self._call(
            "free_tier.provision", params, FreeTierProvisionResult, timeout=timeout
        )

    async def status(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> FreeTierStatusResult:
        """Pure read of the focused profile's free-tier identity state (no network,
        no side effects)."""
        return await self._call(
            "free_tier.status", params, FreeTierStatusResult, timeout=timeout
        )
