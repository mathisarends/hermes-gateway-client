# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from ._missing import MISSING


class CatalogPluginPresence(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    title: Annotated[str, Field(title="Title")]
    state: Annotated[
        Literal["present", "missing_app", "app_not_running", "unknown"],
        Field(
            description="The desktop app a catalog plugin drives, from its ``hermes_platform`` declaration.",
            title="CatalogAppState",
        ),
    ]
    sentence: Annotated[str, Field(title="Sentence")]
    disclosure: Annotated[str, Field(title="Disclosure")]


class LegacyPluginRow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    version: Annotated[str, Field(title="Version")]
    enabled: Annotated[bool, Field(title="Enabled")]
    key: Annotated[str | None, Field(title="Key")] = None
    tools: Annotated[int | None, Field(title="Tools")] = None
    hooks: Annotated[int | None, Field(title="Hooks")] = None
    commands: Annotated[int | None, Field(title="Commands")] = None
    error: Annotated[str | None, Field(title="Error")] = None


class OnboardingCatalogPlugin(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    title: Annotated[str, Field(title="Title")]
    description: Annotated[str, Field(title="Description")]
    tier: Annotated[
        Literal["official", "verified", "community"], Field(title="CatalogTier")
    ]
    platforms: Annotated[list[str], Field(title="Platforms")]
    app_state: Annotated[
        Literal["present", "missing_app", "app_not_running", "unknown"],
        Field(
            description="The desktop app a catalog plugin drives, from its ``hermes_platform`` declaration.",
            title="CatalogAppState",
        ),
    ]
    sentence: Annotated[str, Field(title="Sentence")]


class PluginCatalogLookupEntry(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    repo: Annotated[str, Field(title="Repo")]
    sha: Annotated[str, Field(title="Sha")]
    subdir: Annotated[str, Field(title="Subdir")]
    tier: Annotated[str, Field(title="Tier")] = "community"


class PluginCatalogLookupParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str, Field(title="Name")]


class PluginCatalogLookupResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    status: Annotated[
        Literal["found", "invalid_name", "unknown", "unavailable"],
        Field(title="PluginCatalogLookupStatus"),
    ]
    entry: PluginCatalogLookupEntry | None = None


class PluginCatalogLookupStatus(
    RootModel[Literal["found", "invalid_name", "unknown", "unavailable"]]
):
    root: Annotated[
        Literal["found", "invalid_name", "unknown", "unavailable"],
        Field(title="PluginCatalogLookupStatus"),
    ]


class PluginLiveServer(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    connected: Annotated[bool, Field(title="Connected")]
    tools: Annotated[list[str] | MISSING, Field(title="Tools")] = MISSING
    error: Annotated[str | None, Field(title="Error")] = None


class PluginLiveSkill(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    description: Annotated[str, Field(title="Description")] = ""


class PluginRestartTarget(RootModel[Literal["gateway", "backend"]]):
    root: Annotated[Literal["gateway", "backend"], Field(title="PluginRestartTarget")]


class PluginScanFinding(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    pattern_id: Annotated[str, Field(title="Pattern Id")]
    severity: Annotated[str, Field(title="Severity")]
    category: Annotated[str, Field(title="Category")]
    file: Annotated[str, Field(title="File")]
    line: Annotated[int, Field(title="Line")]
    description: Annotated[str, Field(title="Description")]


class PluginServerRow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    state: Annotated[
        Literal[
            "connected",
            "app_not_running",
            "hermes_not_connected",
            "endpoint_unavailable",
            "no_interactive_session",
            "version_too_old",
            "missing_app",
            "unsupported_gpu",
            "unknown",
        ],
        Field(title="PluginServerState"),
    ]
    sentence: Annotated[str, Field(title="Sentence")]


class PluginServerState(
    RootModel[
        Literal[
            "connected",
            "app_not_running",
            "hermes_not_connected",
            "endpoint_unavailable",
            "no_interactive_session",
            "version_too_old",
            "missing_app",
            "unsupported_gpu",
            "unknown",
        ]
    ]
):
    root: Annotated[
        Literal[
            "connected",
            "app_not_running",
            "hermes_not_connected",
            "endpoint_unavailable",
            "no_interactive_session",
            "version_too_old",
            "missing_app",
            "unsupported_gpu",
            "unknown",
        ],
        Field(title="PluginServerState"),
    ]


class PluginSettingField(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    key: Annotated[str, Field(title="Key")]
    type: Annotated[
        Literal["string", "number", "boolean", "enum", "secret", "json"],
        Field(title="PluginSettingFieldType"),
    ]
    label: Annotated[str, Field(title="Label")]
    description: Annotated[str, Field(title="Description")]
    required: Annotated[bool, Field(title="Required")]
    value: Annotated[Any, Field(title="Value")] = None
    default: Annotated[Any, Field(title="Default")] = None
    choices: Annotated[list[str] | None, Field(title="Choices")] = None
    env: Annotated[str | None, Field(title="Env")] = None
    has_value: Annotated[bool | None, Field(title="Has Value")] = None


class PluginSettingFieldType(
    RootModel[Literal["string", "number", "boolean", "enum", "secret", "json"]]
):
    root: Annotated[
        Literal["string", "number", "boolean", "enum", "secret", "json"],
        Field(title="PluginSettingFieldType"),
    ]


class PluginToolsetRow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    key: Annotated[str, Field(title="Key")]
    label: Annotated[str, Field(title="Label")]
    description: Annotated[str, Field(title="Description")]


class PluginUpdateAllRow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    status: Annotated[
        Literal["updated", "current", "failed", "needs_review"],
        Field(title="PluginUpdateAllStatus"),
    ]
    detail: Annotated[str, Field(title="Detail")] = ""


class PluginUpdateAllSkip(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    reason: Annotated[str, Field(title="Reason")]


class PluginUpdateAllStatus(
    RootModel[Literal["updated", "current", "failed", "needs_review"]]
):
    root: Annotated[
        Literal["updated", "current", "failed", "needs_review"],
        Field(title="PluginUpdateAllStatus"),
    ]


class PluginsAction(
    RootModel[
        Literal[
            "list",
            "toggle",
            "install",
            "inspect",
            "install_desktop",
            "remove_desktop",
            "update",
            "remove",
            "settings",
            "onboarding",
            "presence",
            "update_all",
            "auto_update",
        ]
    ]
):
    root: Annotated[
        Literal[
            "list",
            "toggle",
            "install",
            "inspect",
            "install_desktop",
            "remove_desktop",
            "update",
            "remove",
            "settings",
            "onboarding",
            "presence",
            "update_all",
            "auto_update",
        ],
        Field(title="PluginsAction"),
    ]


class PluginsListParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )


class PluginsListResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    plugins: Annotated[list[LegacyPluginRow], Field(title="Plugins")]
    toolsets: Annotated[list[PluginToolsetRow] | None, Field(title="Toolsets")] = None
    portable_mcp_servers: Annotated[
        list[str] | None, Field(title="Portable Mcp Servers")
    ] = None


class PluginsManageParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    action: Annotated[
        Literal[
            "list",
            "toggle",
            "install",
            "inspect",
            "install_desktop",
            "remove_desktop",
            "update",
            "remove",
            "settings",
            "onboarding",
            "presence",
            "update_all",
            "auto_update",
        ],
        Field(title="PluginsAction"),
    ] = "list"
    key: Annotated[str | None, Field(title="Key")] = None
    name: Annotated[str | None, Field(title="Name")] = None
    enable: Annotated[bool | None, Field(title="Enable")] = None
    identifier: Annotated[str | None, Field(title="Identifier")] = None
    repo: Annotated[str | None, Field(title="Repo")] = None
    catalog_name: Annotated[str | None, Field(title="Catalog Name")] = None
    force: Annotated[bool | None, Field(title="Force")] = None
    ref: Annotated[str | None, Field(title="Ref")] = None
    inspected_sha: Annotated[str | None, Field(title="Inspected Sha")] = None
    accept_capabilities: Annotated[bool | None, Field(title="Accept Capabilities")] = (
        None
    )
    values: Annotated[dict[str, Any] | None, Field(title="Values")] = None
    names: Annotated[list[str] | None, Field(title="Names")] = None


class AgentPluginRow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    key: Annotated[str, Field(title="Key")]
    version: Annotated[str, Field(title="Version")]
    description: Annotated[str, Field(title="Description")]
    source: Annotated[str, Field(title="Source")]
    status: Annotated[str, Field(title="Status")]
    portable: Annotated[bool, Field(title="Portable")]
    install_dir: Annotated[str, Field(title="Install Dir")]
    has_desktop_half: Annotated[bool, Field(title="Has Desktop Half")]
    servers: Annotated[list[PluginServerRow], Field(title="Servers")]
    catalog_name: Annotated[str | None, Field(title="Catalog Name")] = None
    catalog_tier: Annotated[str | None, Field(title="Catalog Tier")] = None
    installed_sha: Annotated[str | None, Field(title="Installed Sha")] = None
    catalog_sha: Annotated[str | None, Field(title="Catalog Sha")] = None
    catalog_version: Annotated[str | None, Field(title="Catalog Version")] = None
    update_available: Annotated[bool | None, Field(title="Update Available")] = None
    update_target: Annotated[str | None, Field(title="Update Target")] = None
    pinned_sha: Annotated[str | None, Field(title="Pinned Sha")] = None
    settings_schema: Annotated[
        list[PluginSettingField] | None, Field(title="Settings Schema")
    ] = None
    tools: Annotated[list[str] | MISSING, Field(title="Tools")] = MISSING


class PluginLiveNow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    mcp_servers: Annotated[
        list[PluginLiveServer] | MISSING, Field(title="Mcp Servers")
    ] = MISSING
    skills: Annotated[list[PluginLiveSkill] | MISSING, Field(title="Skills")] = MISSING


class PluginActivation(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    key: Annotated[str, Field(title="Key")]
    activated_now: Annotated[
        dict[str, list[str]] | MISSING, Field(title="Activated Now")
    ] = MISSING
    live_now: PluginLiveNow | None = None
    deferred: Annotated[dict[str, list[str]] | MISSING, Field(title="Deferred")] = (
        MISSING
    )
    missing_dependencies: Annotated[
        list[str] | MISSING, Field(title="Missing Dependencies")
    ] = MISSING
    missing_in: Annotated[
        list[Literal["gateway", "backend"]] | MISSING, Field(title="Missing In")
    ] = MISSING
    load_error: Annotated[str | None, Field(title="Load Error")] = None


class PluginsManageResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    plugins: Annotated[list[AgentPluginRow] | None, Field(title="Plugins")] = None
    user_count: Annotated[int | None, Field(title="User Count")] = None
    bundled_count: Annotated[int | None, Field(title="Bundled Count")] = None
    ok: Annotated[bool | None, Field(title="Ok")] = None
    unchanged: Annotated[bool | None, Field(title="Unchanged")] = None
    restart_required: Annotated[bool | None, Field(title="Restart Required")] = None
    gateway_reloaded: Annotated[bool | None, Field(title="Gateway Reloaded")] = None
    activation: PluginActivation | None = None
    cleared_memory_provider: Annotated[
        bool | None, Field(title="Cleared Memory Provider")
    ] = None
    name: Annotated[str | None, Field(title="Name")] = None
    plugin: AgentPluginRow | None = None
    plugin_name: Annotated[str | None, Field(title="Plugin Name")] = None
    warnings: Annotated[list[str] | None, Field(title="Warnings")] = None
    missing_env: Annotated[list[str] | None, Field(title="Missing Env")] = None
    python_dependencies: Annotated[
        list[str] | None, Field(title="Python Dependencies")
    ] = None
    known_issues: Annotated[list[str] | None, Field(title="Known Issues")] = None
    after_install_path: Annotated[str | None, Field(title="After Install Path")] = None
    enabled: Annotated[bool | None, Field(title="Enabled")] = None
    sha: Annotated[str | None, Field(title="Sha")] = None
    consent_required: Annotated[bool | None, Field(title="Consent Required")] = None
    delta: Annotated[dict[str, list[str]] | None, Field(title="Delta")] = None
    delta_lines: Annotated[list[str] | None, Field(title="Delta Lines")] = None
    scan_blocked: Annotated[bool | None, Field(title="Scan Blocked")] = None
    scan_verdict: Annotated[str | None, Field(title="Scan Verdict")] = None
    scan_findings: Annotated[
        list[PluginScanFinding] | None, Field(title="Scan Findings")
    ] = None
    error: Annotated[str | None, Field(title="Error")] = None
    written: Annotated[list[str] | None, Field(title="Written")] = None
    onboarding: Annotated[
        list[OnboardingCatalogPlugin] | None, Field(title="Onboarding")
    ] = None
    presence: Annotated[list[CatalogPluginPresence] | None, Field(title="Presence")] = (
        None
    )
    agent: Annotated[bool | None, Field(title="Agent")] = None
    desktop: Annotated[bool | None, Field(title="Desktop")] = None
    agent_name: Annotated[str | None, Field(title="Agent Name")] = None
    desktop_name: Annotated[str | None, Field(title="Desktop Name")] = None
    insecure: Annotated[bool | None, Field(title="Insecure")] = None
    path: Annotated[str | None, Field(title="Path")] = None
    paired_with_agent: Annotated[bool | None, Field(title="Paired With Agent")] = None
    unpaired_from: Annotated[str | None, Field(title="Unpaired From")] = None
    results: Annotated[list[PluginUpdateAllRow] | None, Field(title="Results")] = None
    skipped: Annotated[list[PluginUpdateAllSkip] | None, Field(title="Skipped")] = None
    current: Annotated[int | None, Field(title="Current")] = None
    auto_apply: Annotated[bool | None, Field(title="Auto Apply")] = None
    check_hours: Annotated[float | None, Field(title="Check Hours")] = None
