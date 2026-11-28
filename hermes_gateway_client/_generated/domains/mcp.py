# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class McpAPI(Namespace):
    async def catalog(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.McpCatalogResult:
        return cast(
            models.McpCatalogResult, await self._invoke("mcp.catalog", params, timeout)
        )

    async def servers_add(
        self, params: models.McpServersAddParams, *, timeout: float = 30
    ) -> models.McpServersAddResult:
        return cast(
            models.McpServersAddResult,
            await self._invoke("mcp.servers.add", params, timeout),
        )

    async def servers_list(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.McpServersListResult:
        return cast(
            models.McpServersListResult,
            await self._invoke("mcp.servers.list", params, timeout),
        )

    async def servers_oauth_callback(
        self, params: models.McpOauthCallbackParams, *, timeout: float = 30
    ) -> models.McpOauthCallbackResult:
        return cast(
            models.McpOauthCallbackResult,
            await self._invoke("mcp.servers.oauth.callback", params, timeout),
        )

    async def servers_oauth_cancel(
        self, params: models.McpOauthFlowParams, *, timeout: float = 30
    ) -> models.McpOauthCancelResult:
        return cast(
            models.McpOauthCancelResult,
            await self._invoke("mcp.servers.oauth.cancel", params, timeout),
        )

    async def servers_oauth_poll(
        self, params: models.McpOauthFlowParams, *, timeout: float = 30
    ) -> models.McpOauthPollResult:
        return cast(
            models.McpOauthPollResult,
            await self._invoke("mcp.servers.oauth.poll", params, timeout),
        )

    async def servers_oauth_start(
        self, params: models.McpOauthStartParams, *, timeout: float = 30
    ) -> models.McpOauthStartResult:
        return cast(
            models.McpOauthStartResult,
            await self._invoke("mcp.servers.oauth.start", params, timeout),
        )

    async def servers_remove(
        self, params: models.McpServerNameParams, *, timeout: float = 30
    ) -> models.McpServersRemoveResult:
        return cast(
            models.McpServersRemoveResult,
            await self._invoke("mcp.servers.remove", params, timeout),
        )

    async def servers_set_api_key(
        self, params: models.McpServersSetApiKeyParams, *, timeout: float = 30
    ) -> models.McpServersSetApiKeyResult:
        return cast(
            models.McpServersSetApiKeyResult,
            await self._invoke("mcp.servers.set_api_key", params, timeout),
        )

    async def servers_status(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.McpServersStatusResult:
        return cast(
            models.McpServersStatusResult,
            await self._invoke("mcp.servers.status", params, timeout),
        )

    async def servers_test(
        self, params: models.McpServerNameParams, *, timeout: float = 30
    ) -> models.McpServersTestResult:
        return cast(
            models.McpServersTestResult,
            await self._invoke("mcp.servers.test", params, timeout),
        )
