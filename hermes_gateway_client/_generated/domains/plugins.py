# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    PluginCatalogLookupParams,
    PluginCatalogLookupResult,
    PluginsListParams,
    PluginsListResult,
    PluginsManageParams,
    PluginsManageResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class PluginsAPI(RpcNamespace):
    async def catalog_lookup(
        self, params: PluginCatalogLookupParams, *, timeout: float = 30
    ) -> PluginCatalogLookupResult:
        """One curated plugin-catalog entry by name, from the backend's live
        catalog (cached, with the in-tree fallback and kill list); backs
        hermes://plugin/install?catalog= deep links."""
        return await self._call(
            "plugins.catalog.lookup", params, PluginCatalogLookupResult, timeout=timeout
        )

    async def list(
        self, params: PluginsListParams | None = None, *, timeout: float = 30
    ) -> PluginsListResult:
        """Loaded plugin manager entries (legacy flat view); the Plugins Hub uses
        plugins.manage list."""
        return await self._call(
            "plugins.list", params, PluginsListResult, timeout=timeout
        )

    async def manage(
        self, params: PluginsManageParams | None = None, *, timeout: float = 30
    ) -> PluginsManageResult:
        """Plugins Hub backend: list installed plugins, toggle, git-install, re-pin
        a catalog install, or remove a user install."""
        return await self._call(
            "plugins.manage", params, PluginsManageResult, timeout=timeout
        )
