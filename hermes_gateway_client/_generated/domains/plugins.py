# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class PluginsAPI(Namespace):
    async def catalog_lookup(
        self, params: models.PluginCatalogLookupParams, *, timeout: float = 30
    ) -> models.PluginCatalogLookupResult:
        return cast(
            models.PluginCatalogLookupResult,
            await self._invoke("plugins.catalog.lookup", params, timeout),
        )

    async def list(
        self, params: models.PluginsListParams, *, timeout: float = 30
    ) -> models.PluginsListResult:
        return cast(
            models.PluginsListResult,
            await self._invoke("plugins.list", params, timeout),
        )

    async def manage(
        self, params: models.PluginsManageParams, *, timeout: float = 30
    ) -> models.PluginsManageResult:
        return cast(
            models.PluginsManageResult,
            await self._invoke("plugins.manage", params, timeout),
        )
