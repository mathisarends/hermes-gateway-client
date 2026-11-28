# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class SpawnTreeAPI(Namespace):
    async def list(
        self, params: models.SpawnTreeListParams, *, timeout: float = 30
    ) -> models.SpawnTreeListResult:
        return cast(
            models.SpawnTreeListResult,
            await self._invoke("spawn_tree.list", params, timeout),
        )

    async def load(
        self, params: models.SpawnTreeLoadParams, *, timeout: float = 30
    ) -> models.SpawnTreeLoadResult:
        return cast(
            models.SpawnTreeLoadResult,
            await self._invoke("spawn_tree.load", params, timeout),
        )

    async def save(
        self, params: models.SpawnTreeSaveParams, *, timeout: float = 30
    ) -> models.SpawnTreeSaveResult:
        return cast(
            models.SpawnTreeSaveResult,
            await self._invoke("spawn_tree.save", params, timeout),
        )
