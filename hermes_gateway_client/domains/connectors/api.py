# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

import builtins
from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import (
    AccountOwner,
    ProfileParams,
    SessionOwner,
)
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    Alias,
    ConnectionId,
    ConnectionOperationParams,
    ConnectionOperationStatus,
    ConnectionWakeResult,
    Connector,
    Connector1,
    ConnectorAccountRow,
    ConnectorAccountsParams,
    ConnectorAccountsRemoveParams,
    ConnectorAccountsRemoveResult,
    ConnectorAccountsRenameParams,
    ConnectorAccountsResult,
    ConnectorChange,
    ConnectorPolicyGetResult,
    ConnectorPolicySetParams,
    ConnectorPolicySetResult,
    ConnectorsCatalogResult,
    ConnectorsConnectParams,
    ConnectorsConnectResult,
    ConnectorsListParams,
    ConnectorsListResult,
    ConnectorToolsParams,
    ConnectorToolsResult,
    ToolsChange,
)


class ConnectorsCommand(StrEnum):
    ACCOUNTS = "connectors.accounts"
    ACCOUNTS_REMOVE = "connectors.accounts.remove"
    ACCOUNTS_RENAME = "connectors.accounts.rename"
    CATALOG = "connectors.catalog"
    CONNECT = "connectors.connect"
    LIST = "connectors.list"
    OPERATION_STATUS = "connectors.operation.status"
    OPERATION_WAKE = "connectors.operation.wake"
    POLICY_GET = "connectors.policy.get"
    POLICY_SET = "connectors.policy.set"
    TOOLS = "connectors.tools"


class ConnectorsApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def accounts(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        connector: Connector | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ConnectorAccountsResult:
        """The scoped member's hosted connector accounts, optionally filtered by
        connector slug."""
        rpc_reply = await self._executor.execute(
            method=ConnectorsCommand.ACCOUNTS,
            params=ConnectorAccountsParams.from_fields(
                profile=profile, connector=connector
            ),
            timeout=timeout,
        )
        return decode_result(ConnectorAccountsResult, rpc_reply)

    async def accounts_remove(
        self,
        *,
        connection_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ConnectorAccountsRemoveResult:
        """Remove one hosted connector account owned by the scoped member."""
        rpc_reply = await self._executor.execute(
            method=ConnectorsCommand.ACCOUNTS_REMOVE,
            params=ConnectorAccountsRemoveParams.from_fields(
                connection_id=connection_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(ConnectorAccountsRemoveResult, rpc_reply)

    async def accounts_rename(
        self,
        *,
        connection_id: str,
        alias: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ConnectorAccountRow:
        """Name or rename one hosted connector account owned by the scoped member."""
        rpc_reply = await self._executor.execute(
            method=ConnectorsCommand.ACCOUNTS_RENAME,
            params=ConnectorAccountsRenameParams.from_fields(
                connection_id=connection_id, alias=alias, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(ConnectorAccountRow, rpc_reply)

    async def catalog(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> ConnectorsCatalogResult:
        """The hosted connector catalog available to the scoped member."""
        rpc_reply = await self._executor.execute(
            method=ConnectorsCommand.CATALOG,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(ConnectorsCatalogResult, rpc_reply)

    async def connect(
        self,
        *,
        owner: SessionOwner | AccountOwner,
        connectors: builtins.list[Connector1],
        profile: str | None | MISSING = MISSING,
        reconnect: bool | MISSING = MISSING,
        alias: Alias | None | MISSING = MISSING,
        connection_id: ConnectionId | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ConnectorsConnectResult:
        """Start or re-initiate authorization for named connectors on a session or
        account operation."""
        rpc_reply = await self._executor.execute(
            method=ConnectorsCommand.CONNECT,
            params=ConnectorsConnectParams.from_fields(
                owner=owner,
                connectors=connectors,
                profile=profile,
                reconnect=reconnect,
                alias=alias,
                connection_id=connection_id,
            ),
            timeout=timeout,
        )
        return decode_result(ConnectorsConnectResult, rpc_reply)

    async def list(
        self,
        *,
        owner: SessionOwner | AccountOwner,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ConnectorsListResult:
        """Connector catalog + connection state for one session or profile account
        owner."""
        rpc_reply = await self._executor.execute(
            method=ConnectorsCommand.LIST,
            params=ConnectorsListParams.from_fields(owner=owner, profile=profile),
            timeout=timeout,
        )
        return decode_result(ConnectorsListResult, rpc_reply)

    async def operation_status(
        self,
        *,
        owner: SessionOwner | AccountOwner,
        op_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ConnectionOperationStatus:
        """The current snapshot of one open session or account operation."""
        rpc_reply = await self._executor.execute(
            method=ConnectorsCommand.OPERATION_STATUS,
            params=ConnectionOperationParams.from_fields(
                owner=owner, op_id=op_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(ConnectionOperationStatus, rpc_reply)

    async def operation_wake(
        self,
        *,
        owner: SessionOwner | AccountOwner,
        op_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ConnectionWakeResult:
        """The browser leg came back (hermes://connections/done): read the accounts
        now, not at the next tick."""
        rpc_reply = await self._executor.execute(
            method=ConnectorsCommand.OPERATION_WAKE,
            params=ConnectionOperationParams.from_fields(
                owner=owner, op_id=op_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(ConnectionWakeResult, rpc_reply)

    async def policy_get(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> ConnectorPolicyGetResult:
        """Policy layers for the scoped member, from organization to member scope."""
        rpc_reply = await self._executor.execute(
            method=ConnectorsCommand.POLICY_GET,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(ConnectorPolicyGetResult, rpc_reply)

    async def policy_set(
        self,
        *,
        change: ToolsChange | ConnectorChange,
        expected_revision: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ConnectorPolicySetResult:
        """Apply one scoped member connector or tool-list policy change."""
        rpc_reply = await self._executor.execute(
            method=ConnectorsCommand.POLICY_SET,
            params=ConnectorPolicySetParams.from_fields(
                change=change, expected_revision=expected_revision, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(ConnectorPolicySetResult, rpc_reply)

    async def tools(
        self,
        *,
        slug: str,
        profile: str | None | MISSING = MISSING,
        refresh: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> ConnectorToolsResult:
        """The scoped profile's cached or current tool list for one connector."""
        rpc_reply = await self._executor.execute(
            method=ConnectorsCommand.TOOLS,
            params=ConnectorToolsParams.from_fields(
                slug=slug, profile=profile, refresh=refresh
            ),
            timeout=timeout,
        )
        return decode_result(ConnectorToolsResult, rpc_reply)
