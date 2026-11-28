# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import ProjectFactsParams, ProjectFactsResult


class ProjectCommand(StrEnum):
    FACTS = "project.facts"


class ProjectApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def facts(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        cwd: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProjectFactsResult:
        """Structured project facts for a cwd so UIs don't re-sniff the workspace."""
        rpc_reply = await self._executor.execute(
            method=ProjectCommand.FACTS,
            params=ProjectFactsParams.from_fields(profile=profile, cwd=cwd),
            timeout=timeout,
        )
        return decode_result(ProjectFactsResult, rpc_reply)
