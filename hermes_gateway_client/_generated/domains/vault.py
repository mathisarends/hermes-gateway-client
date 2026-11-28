# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class VaultAPI(Namespace):
    async def add(
        self, params: models.VaultAddParams, *, timeout: float = 30
    ) -> models.VaultAddResult:
        return cast(
            models.VaultAddResult, await self._invoke("vault.add", params, timeout)
        )

    async def list(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.VaultListResult:
        return cast(
            models.VaultListResult, await self._invoke("vault.list", params, timeout)
        )

    async def lock(
        self, params: models.VaultLockParams, *, timeout: float = 30
    ) -> models.VaultLockResult:
        return cast(
            models.VaultLockResult, await self._invoke("vault.lock", params, timeout)
        )

    async def preview_fill(
        self, params: models.VaultPreviewFillParams, *, timeout: float = 30
    ) -> models.VaultPreviewFillResult:
        return cast(
            models.VaultPreviewFillResult,
            await self._invoke("vault.preview.fill", params, timeout),
        )

    async def remove(
        self, params: models.VaultRemoveParams, *, timeout: float = 30
    ) -> models.VaultRemoveResult:
        return cast(
            models.VaultRemoveResult,
            await self._invoke("vault.remove", params, timeout),
        )

    async def source_set(
        self, params: models.VaultSourceSetParams, *, timeout: float = 30
    ) -> models.VaultSourceSetResult:
        return cast(
            models.VaultSourceSetResult,
            await self._invoke("vault.source.set", params, timeout),
        )

    async def sources(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.VaultSourcesResult:
        return cast(
            models.VaultSourcesResult,
            await self._invoke("vault.sources", params, timeout),
        )

    async def unlock(
        self, params: models.VaultUnlockParams, *, timeout: float = 30
    ) -> models.VaultUnlockResult:
        return cast(
            models.VaultUnlockResult,
            await self._invoke("vault.unlock", params, timeout),
        )
