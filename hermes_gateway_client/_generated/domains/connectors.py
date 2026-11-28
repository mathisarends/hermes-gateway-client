# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class ConnectorsAPI(Namespace):
    async def accounts(
        self, params: models.ConnectorAccountsParams, *, timeout: float = 30
    ) -> models.ConnectorAccountsResult:
        return cast(
            models.ConnectorAccountsResult,
            await self._invoke("connectors.accounts", params, timeout),
        )

    async def accounts_remove(
        self, params: models.ConnectorAccountsRemoveParams, *, timeout: float = 30
    ) -> models.ConnectorAccountsRemoveResult:
        return cast(
            models.ConnectorAccountsRemoveResult,
            await self._invoke("connectors.accounts.remove", params, timeout),
        )

    async def accounts_rename(
        self, params: models.ConnectorAccountsRenameParams, *, timeout: float = 30
    ) -> models.ConnectorAccountRow:
        return cast(
            models.ConnectorAccountRow,
            await self._invoke("connectors.accounts.rename", params, timeout),
        )

    async def catalog(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.ConnectorsCatalogResult:
        return cast(
            models.ConnectorsCatalogResult,
            await self._invoke("connectors.catalog", params, timeout),
        )

    async def connect(
        self, params: models.ConnectorsConnectParams, *, timeout: float = 30
    ) -> models.ConnectorsConnectResult:
        return cast(
            models.ConnectorsConnectResult,
            await self._invoke("connectors.connect", params, timeout),
        )

    async def list(
        self, params: models.ConnectorsListParams, *, timeout: float = 30
    ) -> models.ConnectorsListResult:
        return cast(
            models.ConnectorsListResult,
            await self._invoke("connectors.list", params, timeout),
        )

    async def operation_status(
        self, params: models.ConnectionOperationParams, *, timeout: float = 30
    ) -> models.ConnectionOperationStatus:
        return cast(
            models.ConnectionOperationStatus,
            await self._invoke("connectors.operation.status", params, timeout),
        )

    async def operation_wake(
        self, params: models.ConnectionOperationParams, *, timeout: float = 30
    ) -> models.ConnectionWakeResult:
        return cast(
            models.ConnectionWakeResult,
            await self._invoke("connectors.operation.wake", params, timeout),
        )

    async def policy_get(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.ConnectorPolicyGetResult:
        return cast(
            models.ConnectorPolicyGetResult,
            await self._invoke("connectors.policy.get", params, timeout),
        )

    async def policy_set(
        self, params: models.ConnectorPolicySetParams, *, timeout: float = 30
    ) -> models.ConnectorPolicySetResult:
        return cast(
            models.ConnectorPolicySetResult,
            await self._invoke("connectors.policy.set", params, timeout),
        )

    async def tools(
        self, params: models.ConnectorToolsParams, *, timeout: float = 30
    ) -> models.ConnectorToolsResult:
        return cast(
            models.ConnectorToolsResult,
            await self._invoke("connectors.tools", params, timeout),
        )
