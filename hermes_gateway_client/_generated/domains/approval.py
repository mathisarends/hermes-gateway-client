# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast, overload

from .. import models
from ._base import Namespace


class ApprovalAPI(Namespace):
    async def pending(
        self, params: models.ApprovalPendingParams, *, timeout: float = 30
    ) -> models.ApprovalPendingResult:
        return cast(
            models.ApprovalPendingResult,
            await self._invoke("approval.pending", params, timeout),
        )

    async def received(
        self, params: models.ApprovalReceivedParams, *, timeout: float = 30
    ) -> models.ApprovalReceivedResult:
        return cast(
            models.ApprovalReceivedResult,
            await self._invoke("approval.received", params, timeout),
        )

    @overload
    async def respond(
        self, params: models.ApprovalRespondParams, *, timeout: float = 30
    ) -> models.ApprovalRespondResult: ...
    @overload
    async def respond(
        self, params: models.CanonicalApprovalParams, *, timeout: float = 30
    ) -> models.PromptResponseResult: ...
    async def respond(
        self,
        params: models.ApprovalRespondParams | models.CanonicalApprovalParams,
        *,
        timeout: float = 30,
    ) -> models.ApprovalRespondResult | models.PromptResponseResult:
        return cast(
            models.ApprovalRespondResult | models.PromptResponseResult,
            await self._invoke("approval.respond", params, timeout),
        )
