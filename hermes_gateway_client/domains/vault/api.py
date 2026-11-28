# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcNamespace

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


class VaultApi(RpcNamespace):
    async def add(
        self, params: VaultAddParams | None = None, *, timeout: float = 30
    ) -> VaultAddResult:
        """Add a login / payment / address item to the local vault."""
        return await self._call("vault.add", params, VaultAddResult, timeout=timeout)

    async def list(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> VaultListResult:
        """Metadata-only listing across the local vault and every unlocked password
        manager."""
        return await self._call("vault.list", params, VaultListResult, timeout=timeout)

    async def lock(
        self, params: VaultLockParams | None = None, *, timeout: float = 30
    ) -> VaultLockResult:
        """Forget a manager's session token (every manager when no name is given)."""
        return await self._call("vault.lock", params, VaultLockResult, timeout=timeout)

    async def preview_fill(
        self, params: VaultPreviewFillParams, *, timeout: float = 30
    ) -> VaultPreviewFillResult:
        """Fill a saved login into the in-app browser tab the renderer pinned
        (never submits)."""
        return await self._call(
            "vault.preview.fill", params, VaultPreviewFillResult, timeout=timeout
        )

    async def remove(
        self, params: VaultRemoveParams | None = None, *, timeout: float = 30
    ) -> VaultRemoveResult:
        """Remove a local vault item by id."""
        return await self._call(
            "vault.remove", params, VaultRemoveResult, timeout=timeout
        )

    async def source_set(
        self, params: VaultSourceSetParams | None = None, *, timeout: float = 30
    ) -> VaultSourceSetResult:
        """Enable or disable an external password manager (disabling also locks
        it)."""
        return await self._call(
            "vault.source.set", params, VaultSourceSetResult, timeout=timeout
        )

    async def sources(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> VaultSourcesResult:
        """Status of every login source (local vault + detected password managers)."""
        return await self._call(
            "vault.sources", params, VaultSourcesResult, timeout=timeout
        )

    async def unlock(
        self, params: VaultUnlockParams | None = None, *, timeout: float = 30
    ) -> VaultUnlockResult:
        """Unlock a password manager for this session with its master password."""
        return await self._call(
            "vault.unlock", params, VaultUnlockResult, timeout=timeout
        )
