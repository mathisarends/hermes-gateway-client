# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import BrowserManageParams, BrowserManageResult


class BrowserCommand(StrEnum):
    MANAGE = "browser.manage"


class BrowserApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def manage(
        self,
        *,
        action: Literal["status", "connect", "disconnect"] | MISSING = MISSING,
        url: str | None | MISSING = MISSING,
        session_id: str | None | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> BrowserManageResult:
        """Inspect, attach to, or drop the CDP browser the tools use; ``messages``
        narrate a connect."""
        rpc_reply = await self._executor.execute(
            method=BrowserCommand.MANAGE,
            params=BrowserManageParams.from_fields(
                action=action, url=url, session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(BrowserManageResult, rpc_reply)
