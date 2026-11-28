# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcNamespace

from .models import (
    ConnectionOperationParams,
    ConnectionOperationStatus,
    ConnectionWakeResult,
    ConnectorAccountRow,
    ConnectorAccountsParams,
    ConnectorAccountsRemoveParams,
    ConnectorAccountsRemoveResult,
    ConnectorAccountsRenameParams,
    ConnectorAccountsResult,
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
)


class ConnectorsApi(RpcNamespace):
    async def accounts(
        self, params: ConnectorAccountsParams | None = None, *, timeout: float = 30
    ) -> ConnectorAccountsResult:
        """The scoped member's hosted connector accounts, optionally filtered by
        connector slug."""
        return await self._call(
            "connectors.accounts", params, ConnectorAccountsResult, timeout=timeout
        )

    async def accounts_remove(
        self, params: ConnectorAccountsRemoveParams, *, timeout: float = 30
    ) -> ConnectorAccountsRemoveResult:
        """Remove one hosted connector account owned by the scoped member."""
        return await self._call(
            "connectors.accounts.remove",
            params,
            ConnectorAccountsRemoveResult,
            timeout=timeout,
        )

    async def accounts_rename(
        self, params: ConnectorAccountsRenameParams, *, timeout: float = 30
    ) -> ConnectorAccountRow:
        """Name or rename one hosted connector account owned by the scoped member."""
        return await self._call(
            "connectors.accounts.rename", params, ConnectorAccountRow, timeout=timeout
        )

    async def catalog(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> ConnectorsCatalogResult:
        """The hosted connector catalog available to the scoped member."""
        return await self._call(
            "connectors.catalog", params, ConnectorsCatalogResult, timeout=timeout
        )

    async def connect(
        self, params: ConnectorsConnectParams, *, timeout: float = 30
    ) -> ConnectorsConnectResult:
        """Start or re-initiate authorization for named connectors on a session or
        account operation."""
        return await self._call(
            "connectors.connect", params, ConnectorsConnectResult, timeout=timeout
        )

    async def list(
        self, params: ConnectorsListParams, *, timeout: float = 30
    ) -> ConnectorsListResult:
        """Connector catalog + connection state for one session or profile account
        owner."""
        return await self._call(
            "connectors.list", params, ConnectorsListResult, timeout=timeout
        )

    async def operation_status(
        self, params: ConnectionOperationParams, *, timeout: float = 30
    ) -> ConnectionOperationStatus:
        """The current snapshot of one open session or account operation."""
        return await self._call(
            "connectors.operation.status",
            params,
            ConnectionOperationStatus,
            timeout=timeout,
        )

    async def operation_wake(
        self, params: ConnectionOperationParams, *, timeout: float = 30
    ) -> ConnectionWakeResult:
        """The browser leg came back (hermes://connections/done): read the accounts
        now, not at the next tick."""
        return await self._call(
            "connectors.operation.wake", params, ConnectionWakeResult, timeout=timeout
        )

    async def policy_get(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> ConnectorPolicyGetResult:
        """Policy layers for the scoped member, from organization to member scope."""
        return await self._call(
            "connectors.policy.get", params, ConnectorPolicyGetResult, timeout=timeout
        )

    async def policy_set(
        self, params: ConnectorPolicySetParams, *, timeout: float = 30
    ) -> ConnectorPolicySetResult:
        """Apply one scoped member connector or tool-list policy change."""
        return await self._call(
            "connectors.policy.set", params, ConnectorPolicySetResult, timeout=timeout
        )

    async def tools(
        self, params: ConnectorToolsParams, *, timeout: float = 30
    ) -> ConnectorToolsResult:
        """The scoped profile's cached or current tool list for one connector."""
        return await self._call(
            "connectors.tools", params, ConnectorToolsResult, timeout=timeout
        )
