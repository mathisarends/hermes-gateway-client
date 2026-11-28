# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

import builtins
from enum import StrEnum
from typing import Any, Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    PluginCatalogLookupParams,
    PluginCatalogLookupResult,
    PluginsListParams,
    PluginsListResult,
    PluginsManageParams,
    PluginsManageResult,
)


class PluginsCommand(StrEnum):
    CATALOG_LOOKUP = "plugins.catalog.lookup"
    LIST = "plugins.list"
    MANAGE = "plugins.manage"


class PluginsApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def catalog_lookup(
        self, *, name: str, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> PluginCatalogLookupResult:
        """One curated plugin-catalog entry by name, from the backend's live
        catalog (cached, with the in-tree fallback and kill list); backs
        hermes://plugin/install?catalog= deep links."""
        rpc_reply = await self._executor.execute(
            method=PluginsCommand.CATALOG_LOOKUP,
            params=PluginCatalogLookupParams.from_fields(name=name, profile=profile),
            timeout=timeout,
        )
        return decode_result(PluginCatalogLookupResult, rpc_reply)

    async def list(self, *, timeout: float = 30) -> PluginsListResult:
        """Loaded plugin manager entries (legacy flat view); the Plugins Hub uses
        plugins.manage list."""
        rpc_reply = await self._executor.execute(
            method=PluginsCommand.LIST, params=PluginsListParams(), timeout=timeout
        )
        return decode_result(PluginsListResult, rpc_reply)

    async def manage(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        action: Literal[
            "list",
            "toggle",
            "install",
            "inspect",
            "install_desktop",
            "remove_desktop",
            "update",
            "remove",
            "settings",
            "onboarding",
            "presence",
            "update_all",
            "auto_update",
        ]
        | MISSING = MISSING,
        key: str | None | MISSING = MISSING,
        name: str | None | MISSING = MISSING,
        enable: bool | None | MISSING = MISSING,
        identifier: str | None | MISSING = MISSING,
        repo: str | None | MISSING = MISSING,
        catalog_name: str | None | MISSING = MISSING,
        force: bool | None | MISSING = MISSING,
        ref: str | None | MISSING = MISSING,
        inspected_sha: str | None | MISSING = MISSING,
        accept_capabilities: bool | None | MISSING = MISSING,
        values: dict[str, Any] | None | MISSING = MISSING,
        names: builtins.list[str] | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> PluginsManageResult:
        """Plugins Hub backend: list installed plugins, toggle, git-install, re-pin
        a catalog install, or remove a user install."""
        rpc_reply = await self._executor.execute(
            method=PluginsCommand.MANAGE,
            params=PluginsManageParams.from_fields(
                profile=profile,
                action=action,
                key=key,
                name=name,
                enable=enable,
                identifier=identifier,
                repo=repo,
                catalog_name=catalog_name,
                force=force,
                ref=ref,
                inspected_sha=inspected_sha,
                accept_capabilities=accept_capabilities,
                values=values,
                names=names,
            ),
            timeout=timeout,
        )
        return decode_result(PluginsManageResult, rpc_reply)
