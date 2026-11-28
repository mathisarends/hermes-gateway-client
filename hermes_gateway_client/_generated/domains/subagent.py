# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class SubagentAPI(Namespace):
    async def interrupt(
        self, params: models.SubagentIdParams, *, timeout: float = 30
    ) -> models.SubagentInterruptResult:
        return cast(
            models.SubagentInterruptResult,
            await self._invoke("subagent.interrupt", params, timeout),
        )

    async def list(
        self, params: models.SessionParams, *, timeout: float = 30
    ) -> models.SubagentListResult:
        return cast(
            models.SubagentListResult,
            await self._invoke("subagent.list", params, timeout),
        )

    async def roster(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.SubagentRosterResult:
        return cast(
            models.SubagentRosterResult,
            await self._invoke("subagent.roster", params, timeout),
        )

    async def steer(
        self, params: models.SubagentSteerParams, *, timeout: float = 30
    ) -> models.SubagentSteerResult:
        return cast(
            models.SubagentSteerResult,
            await self._invoke("subagent.steer", params, timeout),
        )

    async def tail(
        self, params: models.SubagentIdParams, *, timeout: float = 30
    ) -> models.SubagentTailResult:
        return cast(
            models.SubagentTailResult,
            await self._invoke("subagent.tail", params, timeout),
        )
