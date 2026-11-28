# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import InputDetectDropParams, InputDetectDropResult


class InputCommand(StrEnum):
    DETECT_DROP = "input.detect_drop"


class InputApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def detect_drop(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        text: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> InputDetectDropResult:
        """Recognise a terminal file drop pasted into the composer and turn it into
        an attachment."""
        rpc_reply = await self._executor.execute(
            method=InputCommand.DETECT_DROP,
            params=InputDetectDropParams.from_fields(
                session_id=session_id, profile=profile, text=text
            ),
            timeout=timeout,
        )
        return decode_result(InputDetectDropResult, rpc_reply)
