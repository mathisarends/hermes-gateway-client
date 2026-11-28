# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from hermes_gateway_client._model import IncomingModel, RequestParams
from hermes_gateway_client.domains.models import (
    AccountOwner,
    ConnectionOperationTarget,
    SessionOwner,
)


class ConnectorChangeType(StrEnum):
    CONNECTOR = "connector"
    TOOLS = "tools"


class ConnectorPolicyMode(StrEnum):
    ALLOW = "allow"
    DENY = "deny"
    DENY_ALL = "deny-all"
    UNRESTRICTED = "unrestricted"


class ConnectionWakeResult(IncomingModel):
    status: Literal["ok"]


class ConnectorAccountRow(IncomingModel):
    connection_id: str
    connector: str
    status: Annotated[
        Literal["pending", "active", "failed", "expired", "revoked", "inactive"],
        Field(title="ConnectorAccountStatus"),
    ]
    status_reason: str | None = None
    label: str
    alias: str | None = None
    active: bool
    disabled: bool = False
    created_at: str
    updated_at: str


class ConnectorAccountStatus(
    RootModel[Literal["pending", "active", "failed", "expired", "revoked", "inactive"]]
):
    root: Annotated[
        Literal["pending", "active", "failed", "expired", "revoked", "inactive"],
        Field(title="ConnectorAccountStatus"),
    ]


class Connector(RootModel[str]):
    root: Annotated[str, Field(pattern="^[a-z0-9][a-z0-9_-]*$", title="Connector")]


class ConnectorAccountsParams(RequestParams):
    profile: str | None = None
    connector: Annotated[Connector | None, Field(title="Connector")] = None


class ConnectorAccountsRemoveParams(RequestParams):
    profile: str | None = None
    connection_id: Annotated[str, Field(min_length=1)]


class ConnectorAccountsRemoveResult(IncomingModel):
    connection_id: str
    connector: str
    status: Literal["removed"]


class ConnectorAccountsRenameParams(RequestParams):
    profile: str | None = None
    connection_id: Annotated[str, Field(min_length=1)]
    alias: Annotated[str, Field(pattern="^[a-z0-9][a-z0-9-]{0,31}$")]


class ConnectorAccountsResult(IncomingModel):
    accounts: Annotated[list[ConnectorAccountRow], Field(title="Accounts")]


class ConnectorCatalogRow(IncomingModel):
    slug: str
    name: str
    description: str
    category: str
    logo_url: str | None = None


class ConnectorChange(BaseModel):
    model_config = ConfigDict(extra="forbid")
    type: Literal[ConnectorChangeType.CONNECTOR]
    connector: str
    enabled: bool


class ConnectorPolicyDenyAllBody(IncomingModel):
    mode: Literal[ConnectorPolicyMode.DENY_ALL]


class ConnectorPolicyEffectiveDenyAll(IncomingModel):
    version: Literal[1]
    revision: str
    issued_at_ms: int
    mode: Literal[ConnectorPolicyMode.DENY_ALL]


class ConnectorPolicyEffectiveUnrestricted(IncomingModel):
    version: Literal[1]
    revision: str
    issued_at_ms: int
    mode: Literal[ConnectorPolicyMode.UNRESTRICTED]


class ConnectorPolicyLayerKind(RootModel[Literal["org", "role", "member"]]):
    root: Annotated[
        Literal["org", "role", "member"], Field(title="ConnectorPolicyLayerKind")
    ]


class ConnectorPolicyTags(IncomingModel):
    enable: Annotated[list[str] | None, Field(title="Enable")] = None
    disable: Annotated[list[str] | None, Field(title="Disable")] = None


class ConnectorPolicyUnrestrictedBody(IncomingModel):
    mode: Literal[ConnectorPolicyMode.UNRESTRICTED]


class ConnectorRow(IncomingModel):
    connector: str
    enabled: bool
    connected: bool
    connection_status: (
        Literal["pending", "active", "failed", "expired", "revoked", "inactive"] | None
    )
    status_reason: str | None
    gateway_disabled_tools: Annotated[list[str], Field(title="Gateway Disabled Tools")]


class ConnectorToolFacet(
    RootModel[Literal["read", "write", "destructive", "unclassified"]]
):
    root: Annotated[
        Literal["read", "write", "destructive", "unclassified"],
        Field(title="ConnectorToolFacet"),
    ]


class ConnectorToolRow(IncomingModel):
    slug: str
    name: str
    description: str
    facet: Annotated[
        Literal["read", "write", "destructive", "unclassified"],
        Field(title="ConnectorToolFacet"),
    ]
    hints: Annotated[list[str], Field(title="Hints")]
    categories: Annotated[list[str], Field(title="Categories")]
    no_auth: bool
    deprecated: bool


class ConnectorToolsParams(RequestParams):
    profile: str | None = None
    slug: str
    refresh: bool = False


class ConnectorToolsResult(IncomingModel):
    connector: str
    toolkit_version: str
    etag: str
    fetched_at: float
    source: Annotated[
        Literal["cache", "network", "revalidated"], Field(title="ConnectorToolsSource")
    ]
    stale: bool
    tools: Annotated[list[ConnectorToolRow], Field(title="Tools")]


class ConnectorToolsSource(RootModel[Literal["cache", "network", "revalidated"]]):
    root: Annotated[
        Literal["cache", "network", "revalidated"], Field(title="ConnectorToolsSource")
    ]


class ConnectorsCatalogResult(IncomingModel):
    connectors: Annotated[list[ConnectorCatalogRow], Field(title="Connectors")]


class Alias(RootModel[str]):
    root: Annotated[str, Field(pattern="^[a-z0-9][a-z0-9-]{0,31}$", title="Alias")]


class ConnectionId(RootModel[str]):
    root: Annotated[str, Field(min_length=1, title="Connection Id")]


class ConnectorsListResult(IncomingModel):
    available: bool
    connectors: Annotated[list[ConnectorRow], Field(title="Connectors")]


class ToolsChange(BaseModel):
    model_config = ConfigDict(extra="forbid")
    type: Literal[ConnectorChangeType.TOOLS]
    connector: str
    disabled_tools: Annotated[list[str], Field(max_length=2000, title="Disabled Tools")]


class Connector1(RootModel[str]):
    root: Annotated[str, Field(pattern="^[a-z0-9][a-z0-9_-]*$")]


class ConnectionOperationParams(RequestParams):
    profile: str | None = None
    owner: Annotated[
        SessionOwner | AccountOwner, Field(discriminator="type", title="Owner")
    ]
    op_id: str


class ConnectorPolicyAllowBody(IncomingModel):
    mode: Literal[ConnectorPolicyMode.ALLOW]
    connectors: Annotated[list[str], Field(title="Connectors")]
    tools: dict[str, list[str]]
    tags: ConnectorPolicyTags | None = None


class ConnectorPolicyDenyBody(IncomingModel):
    mode: Literal[ConnectorPolicyMode.DENY]
    disabled_connectors: Annotated[list[str], Field(title="Disabled Connectors")]
    tools: dict[str, list[str]]
    tags: ConnectorPolicyTags | None = None


class ConnectorPolicyEffectiveAllow(IncomingModel):
    version: Literal[1]
    revision: str
    issued_at_ms: int
    mode: Literal[ConnectorPolicyMode.ALLOW]
    connectors: Annotated[list[str], Field(title="Connectors")]
    tools: dict[str, list[str]]
    tags: ConnectorPolicyTags | None = None


class ConnectorPolicyEffectiveDeny(IncomingModel):
    version: Literal[1]
    revision: str
    issued_at_ms: int
    mode: Literal[ConnectorPolicyMode.DENY]
    disabled_connectors: Annotated[list[str], Field(title="Disabled Connectors")]
    tools: dict[str, list[str]]
    tags: ConnectorPolicyTags | None = None


class ConnectorPolicyLayer(IncomingModel):
    kind: Annotated[
        Literal["org", "role", "member"], Field(title="ConnectorPolicyLayerKind")
    ]
    revision: str
    body: Annotated[
        ConnectorPolicyUnrestrictedBody
        | ConnectorPolicyDenyAllBody
        | ConnectorPolicyAllowBody
        | ConnectorPolicyDenyBody,
        Field(discriminator="mode", title="Body"),
    ]


class ConnectorPolicySetParams(RequestParams):
    profile: str | None = None
    change: Annotated[
        ToolsChange | ConnectorChange, Field(discriminator="type", title="Change")
    ]
    expected_revision: Annotated[str, Field(pattern="^[0-7][0-9A-HJKMNP-TV-Z]{25}$")]


class ConnectorPolicySetResult(IncomingModel):
    revision: str
    effective: Annotated[
        ConnectorPolicyEffectiveUnrestricted
        | ConnectorPolicyEffectiveDenyAll
        | ConnectorPolicyEffectiveAllow
        | ConnectorPolicyEffectiveDeny,
        Field(discriminator="mode", title="Effective"),
    ]


class ConnectorsConnectParams(RequestParams):
    profile: str | None = None
    owner: Annotated[
        SessionOwner | AccountOwner, Field(discriminator="type", title="Owner")
    ]
    connectors: Annotated[list[Connector1], Field(min_length=1, title="Connectors")]
    reconnect: bool = False
    alias: Annotated[Alias | None, Field(title="Alias")] = None
    connection_id: Annotated[ConnectionId | None, Field(title="Connection Id")] = None


class ConnectorsConnectResult(IncomingModel):
    op_id: str
    seq: int
    deadline_at: float
    settled: bool
    settled_at: float | None = None
    settled_by: Literal["all_resolved", "continue", "deadline", "interrupt"] | None = (
        None
    )
    targets: Annotated[list[ConnectionOperationTarget], Field(title="Targets")]
    status: Literal["initiated", "settled"] | None = None
    note: str | None = None


class ConnectorsListParams(RequestParams):
    profile: str | None = None
    owner: Annotated[
        SessionOwner | AccountOwner, Field(discriminator="type", title="Owner")
    ]


class ConnectionOperationStatus(IncomingModel):
    op_id: str
    seq: int
    deadline_at: float
    settled: bool
    settled_at: float | None = None
    settled_by: Literal["all_resolved", "continue", "deadline", "interrupt"] | None = (
        None
    )
    targets: Annotated[list[ConnectionOperationTarget], Field(title="Targets")]


class ConnectorPolicyGetResult(IncomingModel):
    layers: Annotated[list[ConnectorPolicyLayer], Field(title="Layers")]
    effective: Annotated[
        ConnectorPolicyEffectiveUnrestricted
        | ConnectorPolicyEffectiveDenyAll
        | ConnectorPolicyEffectiveAllow
        | ConnectorPolicyEffectiveDeny,
        Field(discriminator="mode", title="Effective"),
    ]
