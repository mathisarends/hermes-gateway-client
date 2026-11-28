# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcNamespace

from .models import (
    McpCatalogResult,
    McpOauthCallbackParams,
    McpOauthCallbackResult,
    McpOauthCancelResult,
    McpOauthFlowParams,
    McpOauthPollResult,
    McpOauthStartParams,
    McpOauthStartResult,
    McpServerNameParams,
    McpServersAddParams,
    McpServersAddResult,
    McpServersListResult,
    McpServersRemoveResult,
    McpServersSetApiKeyParams,
    McpServersSetApiKeyResult,
    McpServersStatusResult,
    McpServersTestResult,
)


class McpApi(RpcNamespace):
    async def catalog(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> McpCatalogResult:
        """Curated MCP presets with per-profile installed/enabled state and the env
        keys each needs."""
        return await self._call(
            "mcp.catalog", params, McpCatalogResult, timeout=timeout
        )

    async def servers_add(
        self, params: McpServersAddParams, *, timeout: float = 30
    ) -> McpServersAddResult:
        """Add a server to the profile's config from a catalog preset and/or an
        explicit config."""
        return await self._call(
            "mcp.servers.add", params, McpServersAddResult, timeout=timeout
        )

    async def servers_list(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> McpServersListResult:
        """Configured MCP servers for the (scoped) profile, secrets redacted to
        env-key names."""
        return await self._call(
            "mcp.servers.list", params, McpServersListResult, timeout=timeout
        )

    async def servers_oauth_callback(
        self, params: McpOauthCallbackParams, *, timeout: float = 30
    ) -> McpOauthCallbackResult:
        """Relay a client-captured redirect into a client_redirect_uri flow."""
        return await self._call(
            "mcp.servers.oauth.callback",
            params,
            McpOauthCallbackResult,
            timeout=timeout,
        )

    async def servers_oauth_cancel(
        self, params: McpOauthFlowParams, *, timeout: float = 30
    ) -> McpOauthCancelResult:
        """Cancel a flow owned by the resolved profile, waking its callback worker."""
        return await self._call(
            "mcp.servers.oauth.cancel", params, McpOauthCancelResult, timeout=timeout
        )

    async def servers_oauth_poll(
        self, params: McpOauthFlowParams, *, timeout: float = 30
    ) -> McpOauthPollResult:
        """Poll a flow; approved persists tokens for the profile and returns the
        probed tools."""
        return await self._call(
            "mcp.servers.oauth.poll", params, McpOauthPollResult, timeout=timeout
        )

    async def servers_oauth_start(
        self, params: McpOauthStartParams, *, timeout: float = 30
    ) -> McpOauthStartResult:
        """Begin a PKCE OAuth flow; the client opens auth_url and polls
        mcp.servers.oauth.poll."""
        return await self._call(
            "mcp.servers.oauth.start", params, McpOauthStartResult, timeout=timeout
        )

    async def servers_remove(
        self, params: McpServerNameParams, *, timeout: float = 30
    ) -> McpServersRemoveResult:
        """Drop a server from the profile's config.yaml."""
        return await self._call(
            "mcp.servers.remove", params, McpServersRemoveResult, timeout=timeout
        )

    async def servers_set_api_key(
        self, params: McpServersSetApiKeyParams, *, timeout: float = 30
    ) -> McpServersSetApiKeyResult:
        """Store a credential in the profile's .env and reference it from the
        server config (header or env)."""
        return await self._call(
            "mcp.servers.set_api_key",
            params,
            McpServersSetApiKeyResult,
            timeout=timeout,
        )

    async def servers_status(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> McpServersStatusResult:
        """Cached runtime state per configured server; never connects, probes, or
        starts auth."""
        return await self._call(
            "mcp.servers.status", params, McpServersStatusResult, timeout=timeout
        )

    async def servers_test(
        self, params: McpServerNameParams, *, timeout: float = 30
    ) -> McpServersTestResult:
        """Connect, list tools, disconnect — an OAuth server with no token on disk
        is reported as not ok."""
        return await self._call(
            "mcp.servers.test", params, McpServersTestResult, timeout=timeout
        )
