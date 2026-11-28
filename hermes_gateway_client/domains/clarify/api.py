# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Any

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import PromptResponseResult
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import ClarifyLockParams, ClarifyLockResult, ClarifyRespondParams


class ClarifyCommand(StrEnum):
    LOCK = "clarify.lock"
    RESPOND = "clarify.respond"


class ClarifyApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def lock(
        self,
        *,
        request_id: str,
        question_id: str,
        answer: Any = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ClarifyLockResult:
        """Lock one answer of a batch clarify request (editable until every
        question is locked)."""
        rpc_reply = await self._executor.execute(
            method=ClarifyCommand.LOCK,
            params=ClarifyLockParams.from_fields(
                request_id=request_id,
                question_id=question_id,
                answer=answer,
                profile=profile,
            ),
            timeout=timeout,
        )
        return decode_result(ClarifyLockResult, rpc_reply)

    async def respond(
        self,
        *,
        session_id: str,
        execution_generation: int,
        prompt_id: str,
        answer: str,
        timeout: float = 30,
    ) -> PromptResponseResult:
        """Generation-fenced answer to a pending clarify prompt (empty answer =
        skipped)."""
        rpc_reply = await self._executor.execute(
            method=ClarifyCommand.RESPOND,
            params=ClarifyRespondParams.from_fields(
                session_id=session_id,
                execution_generation=execution_generation,
                prompt_id=prompt_id,
                answer=answer,
            ),
            timeout=timeout,
        )
        return decode_result(PromptResponseResult, rpc_reply)
