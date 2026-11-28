# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import ProfileParams, SessionParams
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    SubagentIdParams,
    SubagentInterruptResult,
    SubagentListResult,
    SubagentRosterResult,
    SubagentSteerParams,
    SubagentSteerResult,
    SubagentTailResult,
)


class SubagentCommand(StrEnum):
    INTERRUPT = "subagent.interrupt"
    LIST = "subagent.list"
    ROSTER = "subagent.roster"
    STEER = "subagent.steer"
    TAIL = "subagent.tail"


class SubagentApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def interrupt(
        self,
        *,
        session_id: str,
        subagent_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SubagentInterruptResult:
        """Hard-interrupt one owned child; ``found`` is false when it already
        finished."""
        rpc_reply = await self._executor.execute(
            method=SubagentCommand.INTERRUPT,
            params=SubagentIdParams.from_fields(
                session_id=session_id, subagent_id=subagent_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(SubagentInterruptResult, rpc_reply)

    async def list(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SubagentListResult:
        """Live children owned by this session (other sessions' children never
        leak)."""
        rpc_reply = await self._executor.execute(
            method=SubagentCommand.LIST,
            params=SessionParams.from_fields(session_id=session_id, profile=profile),
            timeout=timeout,
        )
        return decode_result(SubagentListResult, rpc_reply)

    async def roster(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> SubagentRosterResult:
        """Per-conversation counts of live delegated children and running
        background processes, limited to conversations stored in the named
        profile (launch profile when omitted). Needs no attached session."""
        rpc_reply = await self._executor.execute(
            method=SubagentCommand.ROSTER,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(SubagentRosterResult, rpc_reply)

    async def steer(
        self,
        *,
        session_id: str,
        subagent_id: str,
        text: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SubagentSteerResult:
        """Queue steering text into a live delegated child owned by this session."""
        rpc_reply = await self._executor.execute(
            method=SubagentCommand.STEER,
            params=SubagentSteerParams.from_fields(
                session_id=session_id,
                subagent_id=subagent_id,
                text=text,
                profile=profile,
            ),
            timeout=timeout,
        )
        return decode_result(SubagentSteerResult, rpc_reply)

    async def tail(
        self,
        *,
        session_id: str,
        subagent_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SubagentTailResult:
        """Last 16KB of an owned child's live transcript."""
        rpc_reply = await self._executor.execute(
            method=SubagentCommand.TAIL,
            params=SubagentIdParams.from_fields(
                session_id=session_id, subagent_id=subagent_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(SubagentTailResult, rpc_reply)
