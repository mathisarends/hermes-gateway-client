# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import overload

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import ShellExecResult


class ShellCommand(StrEnum):
    EXEC = "shell.exec"


class ShellApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    @overload
    async def exec(
        self,
        *,
        command: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ShellExecResult: ...
    @overload
    async def exec(
        self,
        *,
        session_id: str,
        command: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ShellExecResult: ...
    async def exec(
        self,
        *,
        command: str,
        profile: str | None | MISSING = MISSING,
        session_id: str | MISSING = MISSING,
        timeout: float = 30,
    ) -> ShellExecResult:
        """Run a safe (non-dangerous) shell command captured for ``!cmd`` / inline
        substitution."""
        params_type = self._executor.params_type(ShellCommand.EXEC)
        rpc_reply = await self._executor.execute(
            method=ShellCommand.EXEC,
            params=params_type.from_fields(
                command=command, profile=profile, session_id=session_id
            ),
            timeout=timeout,
        )
        return decode_result(ShellExecResult, rpc_reply)
