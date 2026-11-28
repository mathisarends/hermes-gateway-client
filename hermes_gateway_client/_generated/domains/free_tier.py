# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class FreeTierAPI(Namespace):
    async def ack_notice(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.FreeTierAckNoticeResult:
        return cast(
            models.FreeTierAckNoticeResult,
            await self._invoke("free_tier.ack_notice", params, timeout),
        )

    async def challenge_result(
        self, params: models.FreeTierChallengeResultParams, *, timeout: float = 30
    ) -> models.FreeTierChallengeResult:
        return cast(
            models.FreeTierChallengeResult,
            await self._invoke("free_tier.challenge_result", params, timeout),
        )

    async def claim_nudge(
        self, params: models.FreeTierClaimNudgeParams, *, timeout: float = 30
    ) -> models.FreeTierClaimNudgeResult:
        return cast(
            models.FreeTierClaimNudgeResult,
            await self._invoke("free_tier.claim_nudge", params, timeout),
        )

    async def provision(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.FreeTierProvisionResult:
        return cast(
            models.FreeTierProvisionResult,
            await self._invoke("free_tier.provision", params, timeout),
        )

    async def status(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.FreeTierStatusResult:
        return cast(
            models.FreeTierStatusResult,
            await self._invoke("free_tier.status", params, timeout),
        )
