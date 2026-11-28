# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from typing import overload

from hermes_gateway_client.domains.shared.models import PromptResponseResult
from hermes_gateway_client.rpc import RpcNamespace

from .models import (
    ApprovalPendingParams,
    ApprovalPendingResult,
    ApprovalReceivedParams,
    ApprovalReceivedResult,
    ApprovalRespondParams,
    ApprovalRespondResult,
    CanonicalApprovalParams,
)


class ApprovalApi(RpcNamespace):
    async def pending(
        self, params: ApprovalPendingParams, *, timeout: float = 30
    ) -> ApprovalPendingResult:
        """Replay the approvals still waiting on this session (reconnect /
        polling)."""
        return await self._call(
            "approval.pending", params, ApprovalPendingResult, timeout=timeout
        )

    async def received(
        self, params: ApprovalReceivedParams, *, timeout: float = 30
    ) -> ApprovalReceivedResult:
        """Tell the backend the card is on screen, so its timeout clock starts."""
        return await self._call(
            "approval.received", params, ApprovalReceivedResult, timeout=timeout
        )

    @overload
    async def respond(
        self, params: ApprovalRespondParams, *, timeout: float = 30
    ) -> ApprovalRespondResult: ...
    @overload
    async def respond(
        self, params: CanonicalApprovalParams, *, timeout: float = 30
    ) -> PromptResponseResult: ...
    async def respond(
        self,
        params: ApprovalRespondParams | CanonicalApprovalParams,
        *,
        timeout: float = 30,
    ) -> ApprovalRespondResult | PromptResponseResult:
        """Deliver the user's decision on a dangerous command (falls back to
        durable identity on a stale sid)."""
        return await self._call(
            "approval.respond",
            params,
            (ApprovalRespondResult, PromptResponseResult),
            timeout=timeout,
        )
