# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Any

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcExecutor, decode_result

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


class McpCommand(StrEnum):
    CATALOG = "mcp.catalog"
    SERVERS_ADD = "mcp.servers.add"
    SERVERS_LIST = "mcp.servers.list"
    SERVERS_OAUTH_CALLBACK = "mcp.servers.oauth.callback"
    SERVERS_OAUTH_CANCEL = "mcp.servers.oauth.cancel"
    SERVERS_OAUTH_POLL = "mcp.servers.oauth.poll"
    SERVERS_OAUTH_START = "mcp.servers.oauth.start"
    SERVERS_REMOVE = "mcp.servers.remove"
    SERVERS_SET_API_KEY = "mcp.servers.set_api_key"
    SERVERS_STATUS = "mcp.servers.status"
    SERVERS_TEST = "mcp.servers.test"


class McpApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def catalog(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> McpCatalogResult:
        """Curated MCP presets with per-profile installed/enabled state and the env
        keys each needs."""
        rpc_reply = await self._executor.execute(
            method=McpCommand.CATALOG,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(McpCatalogResult, rpc_reply)

    async def servers_add(
        self,
        *,
        name: str,
        profile: str | None | MISSING = MISSING,
        preset: str | None | MISSING = MISSING,
        config: dict[str, Any] | None | MISSING = MISSING,
        bearer_token: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> McpServersAddResult:
        """Add a server to the profile's config from a catalog preset and/or an
        explicit config."""
        rpc_reply = await self._executor.execute(
            method=McpCommand.SERVERS_ADD,
            params=McpServersAddParams.from_fields(
                name=name,
                profile=profile,
                preset=preset,
                config=config,
                bearer_token=bearer_token,
            ),
            timeout=timeout,
        )
        return decode_result(McpServersAddResult, rpc_reply)

    async def servers_list(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> McpServersListResult:
        """Configured MCP servers for the (scoped) profile, secrets redacted to
        env-key names."""
        rpc_reply = await self._executor.execute(
            method=McpCommand.SERVERS_LIST,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(McpServersListResult, rpc_reply)

    async def servers_oauth_callback(
        self,
        *,
        name: str,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        code: str | None | MISSING = MISSING,
        state: str | None | MISSING = MISSING,
        error: str | None | MISSING = MISSING,
        iss: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> McpOauthCallbackResult:
        """Relay a client-captured redirect into a client_redirect_uri flow."""
        rpc_reply = await self._executor.execute(
            method=McpCommand.SERVERS_OAUTH_CALLBACK,
            params=McpOauthCallbackParams.from_fields(
                name=name,
                session_id=session_id,
                profile=profile,
                code=code,
                state=state,
                error=error,
                iss=iss,
            ),
            timeout=timeout,
        )
        return decode_result(McpOauthCallbackResult, rpc_reply)

    async def servers_oauth_cancel(
        self,
        *,
        name: str,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> McpOauthCancelResult:
        """Cancel a flow owned by the resolved profile, waking its callback worker."""
        rpc_reply = await self._executor.execute(
            method=McpCommand.SERVERS_OAUTH_CANCEL,
            params=McpOauthFlowParams.from_fields(
                name=name, session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(McpOauthCancelResult, rpc_reply)

    async def servers_oauth_poll(
        self,
        *,
        name: str,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> McpOauthPollResult:
        """Poll a flow; approved persists tokens for the profile and returns the
        probed tools."""
        rpc_reply = await self._executor.execute(
            method=McpCommand.SERVERS_OAUTH_POLL,
            params=McpOauthFlowParams.from_fields(
                name=name, session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(McpOauthPollResult, rpc_reply)

    async def servers_oauth_start(
        self,
        *,
        name: str,
        profile: str | None | MISSING = MISSING,
        client_redirect_uri: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> McpOauthStartResult:
        """Begin a PKCE OAuth flow; the client opens auth_url and polls
        mcp.servers.oauth.poll."""
        rpc_reply = await self._executor.execute(
            method=McpCommand.SERVERS_OAUTH_START,
            params=McpOauthStartParams.from_fields(
                name=name, profile=profile, client_redirect_uri=client_redirect_uri
            ),
            timeout=timeout,
        )
        return decode_result(McpOauthStartResult, rpc_reply)

    async def servers_remove(
        self, *, name: str, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> McpServersRemoveResult:
        """Drop a server from the profile's config.yaml."""
        rpc_reply = await self._executor.execute(
            method=McpCommand.SERVERS_REMOVE,
            params=McpServerNameParams.from_fields(name=name, profile=profile),
            timeout=timeout,
        )
        return decode_result(McpServersRemoveResult, rpc_reply)

    async def servers_set_api_key(
        self,
        *,
        name: str,
        value: str,
        profile: str | None | MISSING = MISSING,
        env_var: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> McpServersSetApiKeyResult:
        """Store a credential in the profile's .env and reference it from the
        server config (header or env)."""
        rpc_reply = await self._executor.execute(
            method=McpCommand.SERVERS_SET_API_KEY,
            params=McpServersSetApiKeyParams.from_fields(
                name=name, value=value, profile=profile, env_var=env_var
            ),
            timeout=timeout,
        )
        return decode_result(McpServersSetApiKeyResult, rpc_reply)

    async def servers_status(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> McpServersStatusResult:
        """Cached runtime state per configured server; never connects, probes, or
        starts auth."""
        rpc_reply = await self._executor.execute(
            method=McpCommand.SERVERS_STATUS,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(McpServersStatusResult, rpc_reply)

    async def servers_test(
        self, *, name: str, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> McpServersTestResult:
        """Connect, list tools, disconnect — an OAuth server with no token on disk
        is reported as not ok."""
        rpc_reply = await self._executor.execute(
            method=McpCommand.SERVERS_TEST,
            params=McpServerNameParams.from_fields(name=name, profile=profile),
            timeout=timeout,
        )
        return decode_result(McpServersTestResult, rpc_reply)
