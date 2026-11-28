# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import PasteCollapseParams, PasteCollapseResult


class PasteCommand(StrEnum):
    COLLAPSE = "paste.collapse"


class PasteApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def collapse(
        self, *, text: str | None | MISSING = MISSING, timeout: float = 30
    ) -> PasteCollapseResult:
        """Spill a large paste to a file and hand back the inline placeholder."""
        rpc_reply = await self._executor.execute(
            method=PasteCommand.COLLAPSE,
            params=PasteCollapseParams.from_fields(text=text),
            timeout=timeout,
        )
        return decode_result(PasteCollapseResult, rpc_reply)
