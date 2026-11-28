# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import DiagnosticsShareNousParams, DiagnosticsShareNousResult


class DiagnosticsCommand(StrEnum):
    SHARE_NOUS = "diagnostics.share_nous"


class DiagnosticsApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def share_nous(
        self,
        *,
        error_context: str | None | MISSING = MISSING,
        extra_files: dict[str, str] | None | MISSING = MISSING,
        log_lines: int | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> DiagnosticsShareNousResult:
        """Upload a force-redacted debug bundle to Nous-internal diagnostics
        storage."""
        rpc_reply = await self._executor.execute(
            method=DiagnosticsCommand.SHARE_NOUS,
            params=DiagnosticsShareNousParams.from_fields(
                error_context=error_context,
                extra_files=extra_files,
                log_lines=log_lines,
            ),
            timeout=timeout,
        )
        return decode_result(DiagnosticsShareNousResult, rpc_reply)
