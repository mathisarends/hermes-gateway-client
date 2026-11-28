# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import TaskIdResult
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import PreviewRestartParams


class PreviewCommand(StrEnum):
    RESTART = "preview.restart"


class PreviewApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def restart(
        self,
        *,
        session_id: str,
        url: str,
        profile: str | None | MISSING = MISSING,
        cwd: str | None | MISSING = MISSING,
        context: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> TaskIdResult:
        """Spawn a hidden agent that brings the desktop preview's dev server back
        up."""
        rpc_reply = await self._executor.execute(
            method=PreviewCommand.RESTART,
            params=PreviewRestartParams.from_fields(
                session_id=session_id,
                url=url,
                profile=profile,
                cwd=cwd,
                context=context,
            ),
            timeout=timeout,
        )
        return decode_result(TaskIdResult, rpc_reply)
