# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams


class CatalogPluginPresence(IncomingModel):
    name: str
    title: str
    state: Annotated[
        Literal["present", "missing_app", "app_not_running", "unknown"],
        Field(
            description="The desktop app a catalog plugin drives, from its ``hermes_platform`` declaration.",
            title="CatalogAppState",
        ),
    ]
    sentence: str
    disclosure: str


class LegacyPluginRow(IncomingModel):
    name: str
    version: str
    enabled: bool
    key: str | None = None
    tools: int | None = None
    hooks: int | None = None
    commands: int | None = None
    error: str | None = None


class OnboardingCatalogPlugin(IncomingModel):
    name: str
    title: str
    description: str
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
    sentence: str


class PluginCatalogLookupEntry(IncomingModel):
    name: str
    repo: str
    sha: str
    subdir: str
    tier: str = "community"


class PluginCatalogLookupParams(RequestParams):
    profile: str | None = None
    name: str


class PluginCatalogLookupResult(IncomingModel):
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


class PluginLiveServer(IncomingModel):
    name: str
    connected: bool
    tools: Annotated[list[str] | MISSING, Field(title="Tools")] = MISSING
    error: str | None = None


class PluginLiveSkill(IncomingModel):
    name: str
    description: str = ""


class PluginRestartTarget(RootModel[Literal["gateway", "backend"]]):
    root: Annotated[Literal["gateway", "backend"], Field(title="PluginRestartTarget")]


class PluginScanFinding(IncomingModel):
    pattern_id: str
    severity: str
    category: str
    file: str
    line: int
    description: str


class PluginServerRow(IncomingModel):
    name: str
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
    sentence: str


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


class PluginSettingField(IncomingModel):
    key: str
    type: Annotated[
        Literal["string", "number", "boolean", "enum", "secret", "json"],
        Field(title="PluginSettingFieldType"),
    ]
    label: str
    description: str
    required: bool
    value: Any = None
    default: Any = None
    choices: Annotated[list[str] | None, Field(title="Choices")] = None
    env: str | None = None
    has_value: bool | None = None


class PluginSettingFieldType(
    RootModel[Literal["string", "number", "boolean", "enum", "secret", "json"]]
):
    root: Annotated[
        Literal["string", "number", "boolean", "enum", "secret", "json"],
        Field(title="PluginSettingFieldType"),
    ]


class PluginToolsetRow(IncomingModel):
    key: str
    label: str
    description: str


class PluginUpdateAllRow(IncomingModel):
    name: str
    status: Annotated[
        Literal["updated", "current", "failed", "needs_review"],
        Field(title="PluginUpdateAllStatus"),
    ]
    detail: str = ""


class PluginUpdateAllSkip(IncomingModel):
    name: str
    reason: str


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


class PluginsListParams(RequestParams):
    pass


class PluginsListResult(IncomingModel):
    plugins: Annotated[list[LegacyPluginRow], Field(title="Plugins")]
    toolsets: Annotated[list[PluginToolsetRow] | None, Field(title="Toolsets")] = None
    portable_mcp_servers: Annotated[
        list[str] | None, Field(title="Portable Mcp Servers")
    ] = None


class PluginsManageParams(RequestParams):
    profile: str | None = None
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
    key: str | None = None
    name: str | None = None
    enable: bool | None = None
    identifier: str | None = None
    repo: str | None = None
    catalog_name: str | None = None
    force: bool | None = None
    ref: str | None = None
    inspected_sha: str | None = None
    accept_capabilities: bool | None = None
    values: Annotated[dict[str, Any] | None, Field(title="Values")] = None
    names: Annotated[list[str] | None, Field(title="Names")] = None


class AgentPluginRow(IncomingModel):
    name: str
    key: str
    version: str
    description: str
    source: str
    status: str
    portable: bool
    install_dir: str
    has_desktop_half: bool
    servers: Annotated[list[PluginServerRow], Field(title="Servers")]
    catalog_name: str | None = None
    catalog_tier: str | None = None
    installed_sha: str | None = None
    catalog_sha: str | None = None
    catalog_version: str | None = None
    update_available: bool | None = None
    update_target: str | None = None
    pinned_sha: str | None = None
    settings_schema: Annotated[
        list[PluginSettingField] | None, Field(title="Settings Schema")
    ] = None
    tools: Annotated[list[str] | MISSING, Field(title="Tools")] = MISSING


class PluginLiveNow(IncomingModel):
    mcp_servers: Annotated[
        list[PluginLiveServer] | MISSING, Field(title="Mcp Servers")
    ] = MISSING
    skills: Annotated[list[PluginLiveSkill] | MISSING, Field(title="Skills")] = MISSING


class PluginActivation(IncomingModel):
    name: str
    key: str
    activated_now: dict[str, list[str]] | MISSING = MISSING
    live_now: PluginLiveNow | None = None
    deferred: dict[str, list[str]] | MISSING = MISSING
    missing_dependencies: Annotated[
        list[str] | MISSING, Field(title="Missing Dependencies")
    ] = MISSING
    missing_in: Annotated[
        list[Literal["gateway", "backend"]] | MISSING, Field(title="Missing In")
    ] = MISSING
    load_error: str | None = None


class PluginsManageResult(IncomingModel):
    plugins: Annotated[list[AgentPluginRow] | None, Field(title="Plugins")] = None
    user_count: int | None = None
    bundled_count: int | None = None
    ok: bool | None = None
    unchanged: bool | None = None
    restart_required: bool | None = None
    gateway_reloaded: bool | None = None
    activation: PluginActivation | None = None
    cleared_memory_provider: bool | None = None
    name: str | None = None
    plugin: AgentPluginRow | None = None
    plugin_name: str | None = None
    warnings: Annotated[list[str] | None, Field(title="Warnings")] = None
    missing_env: Annotated[list[str] | None, Field(title="Missing Env")] = None
    python_dependencies: Annotated[
        list[str] | None, Field(title="Python Dependencies")
    ] = None
    known_issues: Annotated[list[str] | None, Field(title="Known Issues")] = None
    after_install_path: str | None = None
    enabled: bool | None = None
    sha: str | None = None
    consent_required: bool | None = None
    delta: Annotated[dict[str, list[str]] | None, Field(title="Delta")] = None
    delta_lines: Annotated[list[str] | None, Field(title="Delta Lines")] = None
    scan_blocked: bool | None = None
    scan_verdict: str | None = None
    scan_findings: Annotated[
        list[PluginScanFinding] | None, Field(title="Scan Findings")
    ] = None
    error: str | None = None
    written: Annotated[list[str] | None, Field(title="Written")] = None
    onboarding: Annotated[
        list[OnboardingCatalogPlugin] | None, Field(title="Onboarding")
    ] = None
    presence: Annotated[list[CatalogPluginPresence] | None, Field(title="Presence")] = (
        None
    )
    agent: bool | None = None
    desktop: bool | None = None
    agent_name: str | None = None
    desktop_name: str | None = None
    insecure: bool | None = None
    path: str | None = None
    paired_with_agent: bool | None = None
    unpaired_from: str | None = None
    results: Annotated[list[PluginUpdateAllRow] | None, Field(title="Results")] = None
    skipped: Annotated[list[PluginUpdateAllSkip] | None, Field(title="Skipped")] = None
    current: int | None = None
    auto_apply: bool | None = None
    check_hours: float | None = None
