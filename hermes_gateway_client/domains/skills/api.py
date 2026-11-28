# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    SkillsManageParams,
    SkillsManageResult,
    SkillsReloadParams,
    SkillsReloadResult,
)


class SkillsCommand(StrEnum):
    MANAGE = "skills.manage"
    RELOAD = "skills.reload"


class SkillsApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def manage(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        action: Literal["list", "search", "install", "browse", "inspect"]
        | MISSING = MISSING,
        query: str | None | MISSING = MISSING,
        page: int | None | MISSING = MISSING,
        page_size: int | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SkillsManageResult:
        """Skills hub backend: list the profile's skills or search / browse /
        inspect / install from the hub."""
        rpc_reply = await self._executor.execute(
            method=SkillsCommand.MANAGE,
            params=SkillsManageParams.from_fields(
                profile=profile,
                action=action,
                query=query,
                page=page,
                page_size=page_size,
            ),
            timeout=timeout,
        )
        return decode_result(SkillsManageResult, rpc_reply)

    async def reload(
        self,
        *,
        session_id: str | None | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SkillsReloadResult:
        """Re-scan skill dirs; the pre-rendered ``output`` is what /reload-skills
        prints."""
        rpc_reply = await self._executor.execute(
            method=SkillsCommand.RELOAD,
            params=SkillsReloadParams.from_fields(
                session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(SkillsReloadResult, rpc_reply)
