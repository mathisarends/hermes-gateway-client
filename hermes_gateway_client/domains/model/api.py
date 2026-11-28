# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    ModelDisconnectParams,
    ModelDisconnectResult,
    ModelOptionsParams,
    ModelOptionsResult,
    ModelSaveKeyParams,
    ModelSaveKeyResult,
)


class ModelCommand(StrEnum):
    DISCONNECT = "model.disconnect"
    OPTIONS = "model.options"
    SAVE_KEY = "model.save_key"


class ModelApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def disconnect(
        self,
        *,
        slug: str,
        session_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ModelDisconnectResult:
        """Remove every credential (env keys and OAuth state) for a provider."""
        rpc_reply = await self._executor.execute(
            method=ModelCommand.DISCONNECT,
            params=ModelDisconnectParams.from_fields(slug=slug, session_id=session_id),
            timeout=timeout,
        )
        return decode_result(ModelDisconnectResult, rpc_reply)

    async def options(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        session_id: str | None | MISSING = MISSING,
        explicit_only: bool | MISSING = MISSING,
        include_unconfigured: bool | MISSING = MISSING,
        refresh: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> ModelOptionsResult:
        """Provider/model inventory for the picker, layered over the session's live
        provider when given."""
        rpc_reply = await self._executor.execute(
            method=ModelCommand.OPTIONS,
            params=ModelOptionsParams.from_fields(
                profile=profile,
                session_id=session_id,
                explicit_only=explicit_only,
                include_unconfigured=include_unconfigured,
                refresh=refresh,
            ),
            timeout=timeout,
        )
        return decode_result(ModelOptionsResult, rpc_reply)

    async def save_key(
        self,
        *,
        slug: str,
        api_key: str,
        session_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ModelSaveKeyResult:
        """Save an API key for a provider and return its refreshed inventory row."""
        rpc_reply = await self._executor.execute(
            method=ModelCommand.SAVE_KEY,
            params=ModelSaveKeyParams.from_fields(
                slug=slug, api_key=api_key, session_id=session_id
            ),
            timeout=timeout,
        )
        return decode_result(ModelSaveKeyResult, rpc_reply)
