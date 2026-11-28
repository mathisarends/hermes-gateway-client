# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Any

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import LlmOneshotParams, LlmOneshotResult


class LlmCommand(StrEnum):
    ONESHOT = "llm.oneshot"


class LlmApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def oneshot(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        template: str | None | MISSING = MISSING,
        instructions: str | None | MISSING = MISSING,
        input: str | None | MISSING = MISSING,
        variables: dict[str, Any] | None | MISSING = MISSING,
        task: str | None | MISSING = MISSING,
        temperature: float | None | MISSING = MISSING,
        max_tokens: int | None | MISSING = MISSING,
        session_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> LlmOneshotResult:
        """Stateless one-shot LLM completion (titles, ideas) on the session's or
        the task backend."""
        rpc_reply = await self._executor.execute(
            method=LlmCommand.ONESHOT,
            params=LlmOneshotParams.from_fields(
                profile=profile,
                template=template,
                instructions=instructions,
                input=input,
                variables=variables,
                task=task,
                temperature=temperature,
                max_tokens=max_tokens,
                session_id=session_id,
            ),
            timeout=timeout,
        )
        return decode_result(LlmOneshotResult, rpc_reply)
