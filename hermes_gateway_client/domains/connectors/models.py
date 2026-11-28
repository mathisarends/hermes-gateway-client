# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from hermes_gateway_client.domains.shared.models import (
    AccountOwner,
    ConnectionOperationTarget,
    SessionOwner,
)
from hermes_gateway_client.rpc import RequestParams


class ConnectorChangeType(StrEnum):
    CONNECTOR = "connector"
    TOOLS = "tools"


class ConnectorPolicyMode(StrEnum):
    ALLOW = "allow"
    DENY = "deny"
    DENY_ALL = "deny-all"
    UNRESTRICTED = "unrestricted"


class ConnectionWakeResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    status: Annotated[Literal["ok"], Field(title="Status")]


class ConnectorAccountRow(BaseModel):
    model_config = ConfigDict(extra="allow")
    connection_id: Annotated[str, Field(title="Connection Id")]
    connector: Annotated[str, Field(title="Connector")]
    status: Annotated[
        Literal["pending", "active", "failed", "expired", "revoked", "inactive"],
        Field(title="ConnectorAccountStatus"),
    ]
    status_reason: Annotated[str | None, Field(title="Status Reason")] = None
    label: Annotated[str, Field(title="Label")]
    alias: Annotated[str | None, Field(title="Alias")] = None
    active: Annotated[bool, Field(title="Active")]
    disabled: Annotated[bool, Field(title="Disabled")] = False
    created_at: Annotated[str, Field(title="Created At")]
    updated_at: Annotated[str, Field(title="Updated At")]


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
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[str | None, Field(title="Profile")] = None
    connector: Annotated[Connector | None, Field(title="Connector")] = None


class ConnectorAccountsRemoveParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[str | None, Field(title="Profile")] = None
    connection_id: Annotated[str, Field(min_length=1, title="Connection Id")]


class ConnectorAccountsRemoveResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    connection_id: Annotated[str, Field(title="Connection Id")]
    connector: Annotated[str, Field(title="Connector")]
    status: Annotated[Literal["removed"], Field(title="Status")]


class ConnectorAccountsRenameParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[str | None, Field(title="Profile")] = None
    connection_id: Annotated[str, Field(min_length=1, title="Connection Id")]
    alias: Annotated[str, Field(pattern="^[a-z0-9][a-z0-9-]{0,31}$", title="Alias")]


class ConnectorAccountsResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    accounts: Annotated[list[ConnectorAccountRow], Field(title="Accounts")]


class ConnectorCatalogRow(BaseModel):
    model_config = ConfigDict(extra="allow")
    slug: Annotated[str, Field(title="Slug")]
    name: Annotated[str, Field(title="Name")]
    description: Annotated[str, Field(title="Description")]
    category: Annotated[str, Field(title="Category")]
    logo_url: Annotated[str | None, Field(title="Logo Url")] = None


class ConnectorChange(BaseModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal[ConnectorChangeType.CONNECTOR], Field(title="Type")]
    connector: Annotated[str, Field(title="Connector")]
    enabled: Annotated[bool, Field(title="Enabled")]


class ConnectorPolicyDenyAllBody(BaseModel):
    model_config = ConfigDict(extra="allow")
    mode: Annotated[Literal[ConnectorPolicyMode.DENY_ALL], Field(title="Mode")]


class ConnectorPolicyEffectiveDenyAll(BaseModel):
    model_config = ConfigDict(extra="allow")
    version: Annotated[Literal[1], Field(title="Version")]
    revision: Annotated[str, Field(title="Revision")]
    issued_at_ms: Annotated[int, Field(title="Issued At Ms")]
    mode: Annotated[Literal[ConnectorPolicyMode.DENY_ALL], Field(title="Mode")]


class ConnectorPolicyEffectiveUnrestricted(BaseModel):
    model_config = ConfigDict(extra="allow")
    version: Annotated[Literal[1], Field(title="Version")]
    revision: Annotated[str, Field(title="Revision")]
    issued_at_ms: Annotated[int, Field(title="Issued At Ms")]
    mode: Annotated[Literal[ConnectorPolicyMode.UNRESTRICTED], Field(title="Mode")]


class ConnectorPolicyLayerKind(RootModel[Literal["org", "role", "member"]]):
    root: Annotated[
        Literal["org", "role", "member"], Field(title="ConnectorPolicyLayerKind")
    ]


class ConnectorPolicyTags(BaseModel):
    model_config = ConfigDict(extra="allow")
    enable: Annotated[list[str] | None, Field(title="Enable")] = None
    disable: Annotated[list[str] | None, Field(title="Disable")] = None


class ConnectorPolicyUnrestrictedBody(BaseModel):
    model_config = ConfigDict(extra="allow")
    mode: Annotated[Literal[ConnectorPolicyMode.UNRESTRICTED], Field(title="Mode")]


class ConnectorRow(BaseModel):
    model_config = ConfigDict(extra="allow")
    connector: Annotated[str, Field(title="Connector")]
    enabled: Annotated[bool, Field(title="Enabled")]
    connected: Annotated[bool, Field(title="Connected")]
    connection_status: Annotated[
        Literal["pending", "active", "failed", "expired", "revoked", "inactive"] | None,
        Field(title="Connection Status"),
    ]
    status_reason: Annotated[str | None, Field(title="Status Reason")]
    gateway_disabled_tools: Annotated[list[str], Field(title="Gateway Disabled Tools")]


class ConnectorToolFacet(
    RootModel[Literal["read", "write", "destructive", "unclassified"]]
):
    root: Annotated[
        Literal["read", "write", "destructive", "unclassified"],
        Field(title="ConnectorToolFacet"),
    ]


class ConnectorToolRow(BaseModel):
    model_config = ConfigDict(extra="allow")
    slug: Annotated[str, Field(title="Slug")]
    name: Annotated[str, Field(title="Name")]
    description: Annotated[str, Field(title="Description")]
    facet: Annotated[
        Literal["read", "write", "destructive", "unclassified"],
        Field(title="ConnectorToolFacet"),
    ]
    hints: Annotated[list[str], Field(title="Hints")]
    categories: Annotated[list[str], Field(title="Categories")]
    no_auth: Annotated[bool, Field(title="No Auth")]
    deprecated: Annotated[bool, Field(title="Deprecated")]


class ConnectorToolsParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[str | None, Field(title="Profile")] = None
    slug: Annotated[str, Field(title="Slug")]
    refresh: Annotated[bool, Field(title="Refresh")] = False


class ConnectorToolsResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    connector: Annotated[str, Field(title="Connector")]
    toolkit_version: Annotated[str, Field(title="Toolkit Version")]
    etag: Annotated[str, Field(title="Etag")]
    fetched_at: Annotated[float, Field(title="Fetched At")]
    source: Annotated[
        Literal["cache", "network", "revalidated"], Field(title="ConnectorToolsSource")
    ]
    stale: Annotated[bool, Field(title="Stale")]
    tools: Annotated[list[ConnectorToolRow], Field(title="Tools")]


class ConnectorToolsSource(RootModel[Literal["cache", "network", "revalidated"]]):
    root: Annotated[
        Literal["cache", "network", "revalidated"], Field(title="ConnectorToolsSource")
    ]


class ConnectorsCatalogResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    connectors: Annotated[list[ConnectorCatalogRow], Field(title="Connectors")]


class Alias(RootModel[str]):
    root: Annotated[str, Field(pattern="^[a-z0-9][a-z0-9-]{0,31}$", title="Alias")]


class ConnectionId(RootModel[str]):
    root: Annotated[str, Field(min_length=1, title="Connection Id")]


class ConnectorsListResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    available: Annotated[bool, Field(title="Available")]
    connectors: Annotated[list[ConnectorRow], Field(title="Connectors")]


class ToolsChange(BaseModel):
    model_config = ConfigDict(extra="forbid")
    type: Annotated[Literal[ConnectorChangeType.TOOLS], Field(title="Type")]
    connector: Annotated[str, Field(title="Connector")]
    disabled_tools: Annotated[list[str], Field(max_length=2000, title="Disabled Tools")]


class Connector1(RootModel[str]):
    root: Annotated[str, Field(pattern="^[a-z0-9][a-z0-9_-]*$")]


class ConnectionOperationParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[str | None, Field(title="Profile")] = None
    owner: Annotated[
        SessionOwner | AccountOwner, Field(discriminator="type", title="Owner")
    ]
    op_id: Annotated[str, Field(title="Op Id")]


class ConnectorPolicyAllowBody(BaseModel):
    model_config = ConfigDict(extra="allow")
    mode: Annotated[Literal[ConnectorPolicyMode.ALLOW], Field(title="Mode")]
    connectors: Annotated[list[str], Field(title="Connectors")]
    tools: Annotated[dict[str, list[str]], Field(title="Tools")]
    tags: ConnectorPolicyTags | None = None


class ConnectorPolicyDenyBody(BaseModel):
    model_config = ConfigDict(extra="allow")
    mode: Annotated[Literal[ConnectorPolicyMode.DENY], Field(title="Mode")]
    disabled_connectors: Annotated[list[str], Field(title="Disabled Connectors")]
    tools: Annotated[dict[str, list[str]], Field(title="Tools")]
    tags: ConnectorPolicyTags | None = None


class ConnectorPolicyEffectiveAllow(BaseModel):
    model_config = ConfigDict(extra="allow")
    version: Annotated[Literal[1], Field(title="Version")]
    revision: Annotated[str, Field(title="Revision")]
    issued_at_ms: Annotated[int, Field(title="Issued At Ms")]
    mode: Annotated[Literal[ConnectorPolicyMode.ALLOW], Field(title="Mode")]
    connectors: Annotated[list[str], Field(title="Connectors")]
    tools: Annotated[dict[str, list[str]], Field(title="Tools")]
    tags: ConnectorPolicyTags | None = None


class ConnectorPolicyEffectiveDeny(BaseModel):
    model_config = ConfigDict(extra="allow")
    version: Annotated[Literal[1], Field(title="Version")]
    revision: Annotated[str, Field(title="Revision")]
    issued_at_ms: Annotated[int, Field(title="Issued At Ms")]
    mode: Annotated[Literal[ConnectorPolicyMode.DENY], Field(title="Mode")]
    disabled_connectors: Annotated[list[str], Field(title="Disabled Connectors")]
    tools: Annotated[dict[str, list[str]], Field(title="Tools")]
    tags: ConnectorPolicyTags | None = None


class ConnectorPolicyLayer(BaseModel):
    model_config = ConfigDict(extra="allow")
    kind: Annotated[
        Literal["org", "role", "member"], Field(title="ConnectorPolicyLayerKind")
    ]
    revision: Annotated[str, Field(title="Revision")]
    body: Annotated[
        ConnectorPolicyUnrestrictedBody
        | ConnectorPolicyDenyAllBody
        | ConnectorPolicyAllowBody
        | ConnectorPolicyDenyBody,
        Field(discriminator="mode", title="Body"),
    ]


class ConnectorPolicySetParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[str | None, Field(title="Profile")] = None
    change: Annotated[
        ToolsChange | ConnectorChange, Field(discriminator="type", title="Change")
    ]
    expected_revision: Annotated[
        str, Field(pattern="^[0-7][0-9A-HJKMNP-TV-Z]{25}$", title="Expected Revision")
    ]


class ConnectorPolicySetResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    revision: Annotated[str, Field(title="Revision")]
    effective: Annotated[
        ConnectorPolicyEffectiveUnrestricted
        | ConnectorPolicyEffectiveDenyAll
        | ConnectorPolicyEffectiveAllow
        | ConnectorPolicyEffectiveDeny,
        Field(discriminator="mode", title="Effective"),
    ]


class ConnectorsConnectParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[str | None, Field(title="Profile")] = None
    owner: Annotated[
        SessionOwner | AccountOwner, Field(discriminator="type", title="Owner")
    ]
    connectors: Annotated[list[Connector1], Field(min_length=1, title="Connectors")]
    reconnect: Annotated[bool, Field(title="Reconnect")] = False
    alias: Annotated[Alias | None, Field(title="Alias")] = None
    connection_id: Annotated[ConnectionId | None, Field(title="Connection Id")] = None


class ConnectorsConnectResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    op_id: Annotated[str, Field(title="Op Id")]
    seq: Annotated[int, Field(title="Seq")]
    deadline_at: Annotated[float, Field(title="Deadline At")]
    settled: Annotated[bool, Field(title="Settled")]
    settled_at: Annotated[float | None, Field(title="Settled At")] = None
    settled_by: Literal["all_resolved", "continue", "deadline", "interrupt"] | None = (
        None
    )
    targets: Annotated[list[ConnectionOperationTarget], Field(title="Targets")]
    status: Annotated[Literal["initiated", "settled"] | None, Field(title="Status")] = (
        None
    )
    note: Annotated[str | None, Field(title="Note")] = None


class ConnectorsListParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[str | None, Field(title="Profile")] = None
    owner: Annotated[
        SessionOwner | AccountOwner, Field(discriminator="type", title="Owner")
    ]


class ConnectionOperationStatus(BaseModel):
    model_config = ConfigDict(extra="allow")
    op_id: Annotated[str, Field(title="Op Id")]
    seq: Annotated[int, Field(title="Seq")]
    deadline_at: Annotated[float, Field(title="Deadline At")]
    settled: Annotated[bool, Field(title="Settled")]
    settled_at: Annotated[float | None, Field(title="Settled At")] = None
    settled_by: Literal["all_resolved", "continue", "deadline", "interrupt"] | None = (
        None
    )
    targets: Annotated[list[ConnectionOperationTarget], Field(title="Targets")]


class ConnectorPolicyGetResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    layers: Annotated[list[ConnectorPolicyLayer], Field(title="Layers")]
    effective: Annotated[
        ConnectorPolicyEffectiveUnrestricted
        | ConnectorPolicyEffectiveDenyAll
        | ConnectorPolicyEffectiveAllow
        | ConnectorPolicyEffectiveDeny,
        Field(discriminator="mode", title="Effective"),
    ]
