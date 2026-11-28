# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import CliExecParams, CliExecResult


class CliCommand(StrEnum):
    EXEC = "cli.exec"


class CliApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def exec(
        self,
        *,
        argv: list[str],
        timeout: int | None | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        rpc_timeout: float = 30,
    ) -> CliExecResult:
        """Run ``hermes <argv>`` non-interactively and capture its output;
        ``blocked`` explains a refusal."""
        rpc_reply = await self._executor.execute(
            method=CliCommand.EXEC,
            params=CliExecParams.from_fields(
                argv=argv, timeout=timeout, profile=profile
            ),
            timeout=rpc_timeout,
        )
        return decode_result(CliExecResult, rpc_reply)
