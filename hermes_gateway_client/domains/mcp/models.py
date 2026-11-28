# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._model import IncomingModel, RequestParams


class McpCatalogEntry(IncomingModel):
    name: str
    description: str
    connector_slug: str | None = None
    installed: bool
    enabled: bool
    requires: Annotated[list[str], Field(title="Requires")]
    transport: str


class McpCatalogResult(IncomingModel):
    servers: Annotated[list[McpCatalogEntry], Field(title="Servers")]


class McpOauthCallbackParams(RequestParams):
    profile: str | None = None
    name: str
    session_id: str
    code: str | None = None
    state: str | None = None
    error: str | None = None
    iss: str | None = None


class McpOauthCallbackResult(IncomingModel):
    ok: bool
    session_id: str | None = None
    error_message: str | None = None


class McpOauthCancelResult(IncomingModel):
    ok: bool
    status: str | None = None
    error_message: str | None = None


class McpOauthFlowParams(RequestParams):
    profile: str | None = None
    name: str
    session_id: str


class McpOauthPollStatus(RootModel[Literal["pending", "approved", "error"]]):
    root: Annotated[
        Literal["pending", "approved", "error"], Field(title="McpOauthPollStatus")
    ]


class McpOauthStartParams(RequestParams):
    profile: str | None = None
    name: str
    client_redirect_uri: str | None = None


class McpOauthStartResult(IncomingModel):
    ok: bool
    session_id: str
    auth_url: str
    flow: str


class McpProbeTool(IncomingModel):
    name: str
    description: str


class McpRuntimeStatus(
    RootModel[
        Literal["connected", "disabled", "connecting", "failed", "lazy", "configured"]
    ]
):
    root: Annotated[
        Literal["connected", "disabled", "connecting", "failed", "lazy", "configured"],
        Field(title="McpRuntimeStatus"),
    ]


class McpServerNameParams(RequestParams):
    profile: str | None = None
    name: str


class McpServerRuntimeRow(IncomingModel):
    name: str
    transport: str
    tools: int
    connected: bool
    disabled: bool
    status: Annotated[
        Literal["connected", "disabled", "connecting", "failed", "lazy", "configured"],
        Field(title="McpRuntimeStatus"),
    ]
    source: Annotated[Literal["config", "plugin"], Field(title="McpServerSource")]
    plugin: str | None = None
    needs_auth: bool = False


class McpServerSource(RootModel[Literal["config", "plugin"]]):
    root: Annotated[Literal["config", "plugin"], Field(title="McpServerSource")]


class McpServerSummary(IncomingModel):
    name: str
    transport: str
    url: str | None = None
    command: str | None = None
    args: Annotated[list[str], Field(title="Args")]
    env: Annotated[list[str], Field(title="Env")]
    auth: str | None = None
    oauth_tokens_present: bool | None = None
    enabled: bool
    tools: Any = None
    source: Annotated[Literal["config", "plugin"], Field(title="McpServerSource")]
    plugin: str | None = None


class McpServersAddParams(RequestParams):
    profile: str | None = None
    name: str
    preset: str | None = None
    config: Annotated[dict[str, Any] | None, Field(title="Config")] = None
    bearer_token: str | None = None


class McpServersAddResult(IncomingModel):
    ok: bool
    name: str
    server: McpServerSummary


class McpServersListResult(IncomingModel):
    servers: Annotated[list[McpServerSummary], Field(title="Servers")]


class McpServersRemoveResult(IncomingModel):
    ok: bool
    removed: bool


class McpServersSetApiKeyParams(RequestParams):
    profile: str | None = None
    name: str
    value: str
    env_var: str | None = None


class McpServersSetApiKeyResult(IncomingModel):
    ok: bool
    name: str
    env_var: str
    server: McpServerSummary


class McpServersStatusResult(IncomingModel):
    servers: Annotated[list[McpServerRuntimeRow], Field(title="Servers")]
    checked_at: int


class McpServersTestResult(IncomingModel):
    ok: bool
    tools: Annotated[list[McpProbeTool], Field(title="Tools")]
    error: str | None = None
    prompts: int | None = None
    resources: int | None = None
    oauth_needed: bool
    oauth_tokens_present: bool | None = None


class McpOauthPollResult(IncomingModel):
    ok: bool
    status: Annotated[
        Literal["pending", "approved", "error"], Field(title="McpOauthPollStatus")
    ]
    session_id: str | None = None
    error_message: str | None = None
    auth_url: str | None = None
    tools: Annotated[list[McpProbeTool] | None, Field(title="Tools")] = None
