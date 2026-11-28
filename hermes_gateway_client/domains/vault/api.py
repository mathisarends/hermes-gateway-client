# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Any, Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.models import ProfileParams
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    VaultAddParams,
    VaultAddResult,
    VaultListResult,
    VaultLockParams,
    VaultLockResult,
    VaultPreviewFillParams,
    VaultPreviewFillResult,
    VaultRemoveParams,
    VaultRemoveResult,
    VaultSourceSetParams,
    VaultSourceSetResult,
    VaultSourcesResult,
    VaultUnlockParams,
    VaultUnlockResult,
)


class VaultCommand(StrEnum):
    ADD = "vault.add"
    LIST = "vault.list"
    LOCK = "vault.lock"
    PREVIEW_FILL = "vault.preview.fill"
    REMOVE = "vault.remove"
    SOURCE_SET = "vault.source.set"
    SOURCES = "vault.sources"
    UNLOCK = "vault.unlock"


class VaultApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def add(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        kind: Literal["login", "payment", "address"] | None | MISSING = MISSING,
        label: str | None | MISSING = MISSING,
        origin: str | None | MISSING = MISSING,
        secret: dict[str, Any] | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> VaultAddResult:
        """Add a login / payment / address item to the local vault."""
        params = VaultAddParams.from_fields(
            profile=profile, kind=kind, label=label, origin=origin, secret=secret
        )
        rpc_reply = await self._executor.execute(
            method=VaultCommand.ADD, params=params, timeout=timeout
        )
        return decode_result(VaultAddResult, rpc_reply)

    async def list(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> VaultListResult:
        """Metadata-only listing across the local vault and every unlocked password
        manager."""
        params = ProfileParams.from_fields(profile=profile)
        rpc_reply = await self._executor.execute(
            method=VaultCommand.LIST, params=params, timeout=timeout
        )
        return decode_result(VaultListResult, rpc_reply)

    async def lock(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        name: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> VaultLockResult:
        """Forget a manager's session token (every manager when no name is given)."""
        params = VaultLockParams.from_fields(profile=profile, name=name)
        rpc_reply = await self._executor.execute(
            method=VaultCommand.LOCK, params=params, timeout=timeout
        )
        return decode_result(VaultLockResult, rpc_reply)

    async def preview_fill(
        self,
        *,
        handle: str,
        target: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> VaultPreviewFillResult:
        """Fill a saved login into the in-app browser tab the renderer pinned
        (never submits)."""
        params = VaultPreviewFillParams.from_fields(
            handle=handle, target=target, profile=profile
        )
        rpc_reply = await self._executor.execute(
            method=VaultCommand.PREVIEW_FILL, params=params, timeout=timeout
        )
        return decode_result(VaultPreviewFillResult, rpc_reply)

    async def remove(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> VaultRemoveResult:
        """Remove a local vault item by id."""
        params = VaultRemoveParams.from_fields(profile=profile, id=id)
        rpc_reply = await self._executor.execute(
            method=VaultCommand.REMOVE, params=params, timeout=timeout
        )
        return decode_result(VaultRemoveResult, rpc_reply)

    async def source_set(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        name: str | None | MISSING = MISSING,
        enabled: bool | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> VaultSourceSetResult:
        """Enable or disable an external password manager (disabling also locks
        it)."""
        params = VaultSourceSetParams.from_fields(
            profile=profile, name=name, enabled=enabled
        )
        rpc_reply = await self._executor.execute(
            method=VaultCommand.SOURCE_SET, params=params, timeout=timeout
        )
        return decode_result(VaultSourceSetResult, rpc_reply)

    async def sources(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> VaultSourcesResult:
        """Status of every login source (local vault + detected password managers)."""
        params = ProfileParams.from_fields(profile=profile)
        rpc_reply = await self._executor.execute(
            method=VaultCommand.SOURCES, params=params, timeout=timeout
        )
        return decode_result(VaultSourcesResult, rpc_reply)

    async def unlock(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        name: str | None | MISSING = MISSING,
        password: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> VaultUnlockResult:
        """Unlock a password manager for this session with its master password."""
        params = VaultUnlockParams.from_fields(
            profile=profile, name=name, password=password
        )
        rpc_reply = await self._executor.execute(
            method=VaultCommand.UNLOCK, params=params, timeout=timeout
        )
        return decode_result(VaultUnlockResult, rpc_reply)
