# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import ProfileParams, SessionParams
from hermes_gateway_client.rpc import RpcNamespace

from .models import (
    SubagentIdParams,
    SubagentInterruptResult,
    SubagentListResult,
    SubagentRosterResult,
    SubagentSteerParams,
    SubagentSteerResult,
    SubagentTailResult,
)


class SubagentApi(RpcNamespace):
    async def interrupt(
        self, params: SubagentIdParams, *, timeout: float = 30
    ) -> SubagentInterruptResult:
        """Hard-interrupt one owned child; ``found`` is false when it already
        finished."""
        return await self._call(
            "subagent.interrupt", params, SubagentInterruptResult, timeout=timeout
        )

    async def list(
        self, params: SessionParams, *, timeout: float = 30
    ) -> SubagentListResult:
        """Live children owned by this session (other sessions' children never
        leak)."""
        return await self._call(
            "subagent.list", params, SubagentListResult, timeout=timeout
        )

    async def roster(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> SubagentRosterResult:
        """Per-conversation counts of live delegated children and running
        background processes, limited to conversations stored in the named
        profile (launch profile when omitted). Needs no attached session."""
        return await self._call(
            "subagent.roster", params, SubagentRosterResult, timeout=timeout
        )

    async def steer(
        self, params: SubagentSteerParams, *, timeout: float = 30
    ) -> SubagentSteerResult:
        """Queue steering text into a live delegated child owned by this session."""
        return await self._call(
            "subagent.steer", params, SubagentSteerResult, timeout=timeout
        )

    async def tail(
        self, params: SubagentIdParams, *, timeout: float = 30
    ) -> SubagentTailResult:
        """Last 16KB of an owned child's live transcript."""
        return await self._call(
            "subagent.tail", params, SubagentTailResult, timeout=timeout
        )
