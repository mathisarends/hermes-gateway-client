# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel


class McpCatalogEntry(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    description: Annotated[str, Field(title="Description")]
    connector_slug: Annotated[str | None, Field(title="Connector Slug")] = None
    installed: Annotated[bool, Field(title="Installed")]
    enabled: Annotated[bool, Field(title="Enabled")]
    requires: Annotated[list[str], Field(title="Requires")]
    transport: Annotated[str, Field(title="Transport")]


class McpCatalogResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    servers: Annotated[list[McpCatalogEntry], Field(title="Servers")]


class McpOauthCallbackParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str, Field(title="Name")]
    session_id: Annotated[str, Field(title="Session Id")]
    code: Annotated[str | None, Field(title="Code")] = None
    state: Annotated[str | None, Field(title="State")] = None
    error: Annotated[str | None, Field(title="Error")] = None
    iss: Annotated[str | None, Field(title="Iss")] = None


class McpOauthCallbackResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    error_message: Annotated[str | None, Field(title="Error Message")] = None


class McpOauthCancelResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    status: Annotated[str | None, Field(title="Status")] = None
    error_message: Annotated[str | None, Field(title="Error Message")] = None


class McpOauthFlowParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str, Field(title="Name")]
    session_id: Annotated[str, Field(title="Session Id")]


class McpOauthPollStatus(RootModel[Literal["pending", "approved", "error"]]):
    root: Annotated[
        Literal["pending", "approved", "error"], Field(title="McpOauthPollStatus")
    ]


class McpOauthStartParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str, Field(title="Name")]
    client_redirect_uri: Annotated[str | None, Field(title="Client Redirect Uri")] = (
        None
    )


class McpOauthStartResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    session_id: Annotated[str, Field(title="Session Id")]
    auth_url: Annotated[str, Field(title="Auth Url")]
    flow: Annotated[str, Field(title="Flow")]


class McpProbeTool(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    description: Annotated[str, Field(title="Description")]


class McpRuntimeStatus(
    RootModel[
        Literal["connected", "disabled", "connecting", "failed", "lazy", "configured"]
    ]
):
    root: Annotated[
        Literal["connected", "disabled", "connecting", "failed", "lazy", "configured"],
        Field(title="McpRuntimeStatus"),
    ]


class McpServerNameParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str, Field(title="Name")]


class McpServerRuntimeRow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    transport: Annotated[str, Field(title="Transport")]
    tools: Annotated[int, Field(title="Tools")]
    connected: Annotated[bool, Field(title="Connected")]
    disabled: Annotated[bool, Field(title="Disabled")]
    status: Annotated[
        Literal["connected", "disabled", "connecting", "failed", "lazy", "configured"],
        Field(title="McpRuntimeStatus"),
    ]
    source: Annotated[Literal["config", "plugin"], Field(title="McpServerSource")]
    plugin: Annotated[str | None, Field(title="Plugin")] = None
    needs_auth: Annotated[bool, Field(title="Needs Auth")] = False


class McpServerSource(RootModel[Literal["config", "plugin"]]):
    root: Annotated[Literal["config", "plugin"], Field(title="McpServerSource")]


class McpServerSummary(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    transport: Annotated[str, Field(title="Transport")]
    url: Annotated[str | None, Field(title="Url")] = None
    command: Annotated[str | None, Field(title="Command")] = None
    args: Annotated[list[str], Field(title="Args")]
    env: Annotated[list[str], Field(title="Env")]
    auth: Annotated[str | None, Field(title="Auth")] = None
    oauth_tokens_present: Annotated[
        bool | None, Field(title="Oauth Tokens Present")
    ] = None
    enabled: Annotated[bool, Field(title="Enabled")]
    tools: Annotated[Any, Field(title="Tools")] = None
    source: Annotated[Literal["config", "plugin"], Field(title="McpServerSource")]
    plugin: Annotated[str | None, Field(title="Plugin")] = None


class McpServersAddParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str, Field(title="Name")]
    preset: Annotated[str | None, Field(title="Preset")] = None
    config: Annotated[dict[str, Any] | None, Field(title="Config")] = None
    bearer_token: Annotated[str | None, Field(title="Bearer Token")] = None


class McpServersAddResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    name: Annotated[str, Field(title="Name")]
    server: McpServerSummary


class McpServersListResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    servers: Annotated[list[McpServerSummary], Field(title="Servers")]


class McpServersRemoveResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    removed: Annotated[bool, Field(title="Removed")]


class McpServersSetApiKeyParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str, Field(title="Name")]
    value: Annotated[str, Field(title="Value")]
    env_var: Annotated[str | None, Field(title="Env Var")] = None


class McpServersSetApiKeyResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    name: Annotated[str, Field(title="Name")]
    env_var: Annotated[str, Field(title="Env Var")]
    server: McpServerSummary


class McpServersStatusResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    servers: Annotated[list[McpServerRuntimeRow], Field(title="Servers")]
    checked_at: Annotated[int, Field(title="Checked At")]


class McpServersTestResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    tools: Annotated[list[McpProbeTool], Field(title="Tools")]
    error: Annotated[str | None, Field(title="Error")] = None
    prompts: Annotated[int | None, Field(title="Prompts")] = None
    resources: Annotated[int | None, Field(title="Resources")] = None
    oauth_needed: Annotated[bool, Field(title="Oauth Needed")]
    oauth_tokens_present: Annotated[
        bool | None, Field(title="Oauth Tokens Present")
    ] = None


class McpOauthPollResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    status: Annotated[
        Literal["pending", "approved", "error"], Field(title="McpOauthPollStatus")
    ]
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    error_message: Annotated[str | None, Field(title="Error Message")] = None
    auth_url: Annotated[str | None, Field(title="Auth Url")] = None
    tools: Annotated[list[McpProbeTool] | None, Field(title="Tools")] = None
