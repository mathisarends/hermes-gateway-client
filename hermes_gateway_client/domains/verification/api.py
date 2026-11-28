# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import VerificationStatusParams, VerificationStatusResult


class VerificationCommand(StrEnum):
    STATUS = "verification.status"


class VerificationApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def status(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        session_id: str | None | MISSING = MISSING,
        session_key: str | None | MISSING = MISSING,
        cwd: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> VerificationStatusResult:
        """Best known verification evidence for a cwd/session; read-only, never
        runs checks."""
        rpc_reply = await self._executor.execute(
            method=VerificationCommand.STATUS,
            params=VerificationStatusParams.from_fields(
                profile=profile, session_id=session_id, session_key=session_key, cwd=cwd
            ),
            timeout=timeout,
        )
        return decode_result(VerificationStatusResult, rpc_reply)
