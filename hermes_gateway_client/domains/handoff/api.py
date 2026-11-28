# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import SessionParams
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    HandoffFailParams,
    HandoffFailResult,
    HandoffRequestParams,
    HandoffRequestResult,
    HandoffStateResult,
)


class HandoffCommand(StrEnum):
    FAIL = "handoff.fail"
    REQUEST = "handoff.request"
    STATE = "handoff.state"


class HandoffApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def fail(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        error: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> HandoffFailResult:
        """Fail a not-yet-claimed handoff (client poll timeout); CAS against the
        watcher."""
        rpc_reply = await self._executor.execute(
            method=HandoffCommand.FAIL,
            params=HandoffFailParams.from_fields(
                session_id=session_id, profile=profile, error=error
            ),
            timeout=timeout,
        )
        return decode_result(HandoffFailResult, rpc_reply)

    async def request(
        self,
        *,
        session_id: str,
        platform: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> HandoffRequestResult:
        """Queue a handoff to a messaging platform's home channel; the gateway
        watcher claims it."""
        rpc_reply = await self._executor.execute(
            method=HandoffCommand.REQUEST,
            params=HandoffRequestParams.from_fields(
                session_id=session_id, platform=platform, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(HandoffRequestResult, rpc_reply)

    async def state(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> HandoffStateResult:
        """Poll the handoff row for this session."""
        rpc_reply = await self._executor.execute(
            method=HandoffCommand.STATE,
            params=SessionParams.from_fields(session_id=session_id, profile=profile),
            timeout=timeout,
        )
        return decode_result(HandoffStateResult, rpc_reply)
