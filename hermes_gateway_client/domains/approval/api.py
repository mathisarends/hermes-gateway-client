# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import overload

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import PromptResponseResult
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    ApprovalPendingParams,
    ApprovalPendingResult,
    ApprovalReceivedParams,
    ApprovalReceivedResult,
    ApprovalRespondResult,
)


class ApprovalCommand(StrEnum):
    PENDING = "approval.pending"
    RECEIVED = "approval.received"
    RESPOND = "approval.respond"


class ApprovalApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def pending(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ApprovalPendingResult:
        """Replay the approvals still waiting on this session (reconnect /
        polling)."""
        rpc_reply = await self._executor.execute(
            method=ApprovalCommand.PENDING,
            params=ApprovalPendingParams.from_fields(
                session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(ApprovalPendingResult, rpc_reply)

    async def received(
        self,
        *,
        session_id: str,
        request_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ApprovalReceivedResult:
        """Tell the backend the card is on screen, so its timeout clock starts."""
        rpc_reply = await self._executor.execute(
            method=ApprovalCommand.RECEIVED,
            params=ApprovalReceivedParams.from_fields(
                session_id=session_id, request_id=request_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(ApprovalReceivedResult, rpc_reply)

    @overload
    async def respond(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        choice: str | None | MISSING = MISSING,
        all: bool | None | MISSING = MISSING,
        request_id: str | None | MISSING = MISSING,
        reason: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ApprovalRespondResult: ...
    @overload
    async def respond(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        session_id: str,
        execution_generation: int,
        prompt_id: str,
        choice: str,
        timeout: float = 30,
    ) -> PromptResponseResult: ...
    async def respond(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        choice: str | None | MISSING = MISSING,
        all: bool | None | MISSING = MISSING,
        request_id: str | None | MISSING = MISSING,
        reason: str | None | MISSING = MISSING,
        execution_generation: int | MISSING = MISSING,
        prompt_id: str | MISSING = MISSING,
        timeout: float = 30,
    ) -> ApprovalRespondResult | PromptResponseResult:
        """Deliver the user's decision on a dangerous command (falls back to
        durable identity on a stale sid)."""
        params_type = self._executor.params_type(ApprovalCommand.RESPOND)
        rpc_reply = await self._executor.execute(
            method=ApprovalCommand.RESPOND,
            params=params_type.from_fields(
                session_id=session_id,
                profile=profile,
                choice=choice,
                all=all,
                request_id=request_id,
                reason=reason,
                execution_generation=execution_generation,
                prompt_id=prompt_id,
            ),
            timeout=timeout,
        )
        return decode_result((ApprovalRespondResult, PromptResponseResult), rpc_reply)
