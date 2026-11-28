# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    SpawnTreeListParams,
    SpawnTreeListResult,
    SpawnTreeLoadParams,
    SpawnTreeLoadResult,
    SpawnTreeSaveParams,
    SpawnTreeSaveResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class SpawnTreeAPI(RpcNamespace):
    async def list(
        self, params: SpawnTreeListParams | None = None, *, timeout: float = 30
    ) -> SpawnTreeListResult:
        """Saved spawn-tree snapshots, newest first."""
        return await self._call(
            "spawn_tree.list", params, SpawnTreeListResult, timeout=timeout
        )

    async def load(
        self, params: SpawnTreeLoadParams, *, timeout: float = 30
    ) -> SpawnTreeLoadResult:
        """Read one saved spawn-tree snapshot (path must be under the spawn-trees
        root)."""
        return await self._call(
            "spawn_tree.load", params, SpawnTreeLoadResult, timeout=timeout
        )

    async def save(
        self, params: SpawnTreeSaveParams, *, timeout: float = 30
    ) -> SpawnTreeSaveResult:
        """Persist a finished delegation tree snapshot under the session's spawn-
        trees dir."""
        return await self._call(
            "spawn_tree.save", params, SpawnTreeSaveResult, timeout=timeout
        )
