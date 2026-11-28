# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Any

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import RequestAnswerParams, RequestAnswerResult


class RequestCommand(StrEnum):
    ANSWER = "request.answer"


class RequestApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def answer(
        self,
        *,
        id: str,
        result: dict[str, Any],
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> RequestAnswerResult:
        """Answer an open server→client request from a client that never received
        the frame."""
        rpc_reply = await self._executor.execute(
            method=RequestCommand.ANSWER,
            params=RequestAnswerParams.from_fields(
                id=id, result=result, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(RequestAnswerResult, rpc_reply)
