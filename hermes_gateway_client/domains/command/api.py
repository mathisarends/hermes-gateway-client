# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    CommandDispatchParams,
    CommandDispatchResult,
    CommandObserveParams,
    CommandObserveResult,
    CommandResolveParams,
    CommandResolveResult,
)


class CommandCommand(StrEnum):
    DISPATCH = "command.dispatch"
    OBSERVE = "command.observe"
    RESOLVE = "command.resolve"


class CommandApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def dispatch(
        self,
        *,
        name: str,
        arg: str | None | MISSING = MISSING,
        session_id: str | None | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> CommandDispatchResult:
        """Run a quick/plugin/bundle/skill/built-in slash command and answer a
        structured directive."""
        rpc_reply = await self._executor.execute(
            method=CommandCommand.DISPATCH,
            params=CommandDispatchParams.from_fields(
                name=name, arg=arg, session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(CommandDispatchResult, rpc_reply)

    async def observe(
        self,
        *,
        session_id: str,
        name: str,
        arg: str | None | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> CommandObserveResult:
        """Fire-only: a recognized command the classic CLI or the TUI runs itself;
        the gateway fires `pre_command` for it in the session's profile after
        replying (`queued` false: not fired)."""
        rpc_reply = await self._executor.execute(
            method=CommandCommand.OBSERVE,
            params=CommandObserveParams.from_fields(
                session_id=session_id, name=name, arg=arg, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(CommandObserveResult, rpc_reply)

    async def resolve(
        self,
        *,
        name: str | None | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> CommandResolveResult:
        """Canonical registry command for a name or alias."""
        rpc_reply = await self._executor.execute(
            method=CommandCommand.RESOLVE,
            params=CommandResolveParams.from_fields(name=name, profile=profile),
            timeout=timeout,
        )
        return decode_result(CommandResolveResult, rpc_reply)
