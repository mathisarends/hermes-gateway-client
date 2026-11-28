# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Any, Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    CanonicalConfigGetResult,
    ConfigGetParams,
    ConfigGetResult,
    ConfigSetResult,
    ConfigShowParams,
    ConfigShowResult,
)


class ConfigCommand(StrEnum):
    GET = "config.get"
    SET = "config.set"
    SHOW = "config.show"


class ConfigApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def get(
        self,
        *,
        key: str,
        profile: str | None | MISSING = MISSING,
        cwd: str | None | MISSING = MISSING,
        session_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ConfigGetResult | CanonicalConfigGetResult:
        """Read one normalised config value (or the whole effective config) the way
        the UIs render it."""
        rpc_reply = await self._executor.execute(
            method=ConfigCommand.GET,
            params=ConfigGetParams.from_fields(
                key=key, profile=profile, cwd=cwd, session_id=session_id
            ),
            timeout=timeout,
        )
        return decode_result((ConfigGetResult, CanonicalConfigGetResult), rpc_reply)

    async def set(
        self,
        *,
        key: str,
        profile: str | None | MISSING = MISSING,
        value: Any = MISSING,
        session_id: str | None | MISSING = MISSING,
        scope: str | None | Literal["session", "global"] | MISSING = MISSING,
        confirm_expensive_model: bool | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ConfigSetResult:
        """Change one config key (persisted or session-scoped) and read back the
        normalised value."""
        params_type = self._executor.params_type(ConfigCommand.SET)
        rpc_reply = await self._executor.execute(
            method=ConfigCommand.SET,
            params=params_type.from_fields(
                key=key,
                profile=profile,
                value=value,
                session_id=session_id,
                scope=scope,
                confirm_expensive_model=confirm_expensive_model,
            ),
            timeout=timeout,
        )
        return decode_result(ConfigSetResult, rpc_reply)

    async def show(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> ConfigShowResult:
        """Masked, display-ready config summary (model / agent / environment rows)."""
        rpc_reply = await self._executor.execute(
            method=ConfigCommand.SHOW,
            params=ConfigShowParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(ConfigShowResult, rpc_reply)
