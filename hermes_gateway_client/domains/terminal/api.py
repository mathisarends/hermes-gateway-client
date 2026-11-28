# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import TerminalResizeParams, TerminalResizeResult


class TerminalCommand(StrEnum):
    RESIZE = "terminal.resize"


class TerminalApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def resize(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        cols: int | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> TerminalResizeResult:
        """Record the client's column width for server-side rendering."""
        rpc_reply = await self._executor.execute(
            method=TerminalCommand.RESIZE,
            params=TerminalResizeParams.from_fields(
                session_id=session_id, profile=profile, cols=cols
            ),
            timeout=timeout,
        )
        return decode_result(TerminalResizeResult, rpc_reply)
