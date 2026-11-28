# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    CommandDispatchParams,
    CommandDispatchResult,
    CommandObserveParams,
    CommandObserveResult,
    CommandResolveParams,
    CommandResolveResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class CommandAPI(RpcNamespace):
    async def dispatch(
        self, params: CommandDispatchParams, *, timeout: float = 30
    ) -> CommandDispatchResult:
        """Run a quick/plugin/bundle/skill/built-in slash command and answer a
        structured directive."""
        return await self._call(
            "command.dispatch", params, CommandDispatchResult, timeout=timeout
        )

    async def observe(
        self, params: CommandObserveParams, *, timeout: float = 30
    ) -> CommandObserveResult:
        """Fire-only: a recognized command the classic CLI or the TUI runs itself;
        the gateway fires `pre_command` for it in the session's profile after
        replying (`queued` false: not fired)."""
        return await self._call(
            "command.observe", params, CommandObserveResult, timeout=timeout
        )

    async def resolve(
        self, params: CommandResolveParams | None = None, *, timeout: float = 30
    ) -> CommandResolveResult:
        """Canonical registry command for a name or alias."""
        return await self._call(
            "command.resolve", params, CommandResolveResult, timeout=timeout
        )
