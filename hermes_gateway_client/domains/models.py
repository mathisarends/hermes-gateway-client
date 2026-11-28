# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams


class OwnerType(StrEnum):
    ACCOUNT = "account"
    SESSION = "session"


class AccountOwner(BaseModel):
    model_config = ConfigDict(extra="forbid")
    type: Literal[OwnerType.ACCOUNT]


class ApprovalChoice(RootModel[Literal["once", "session", "always", "deny"]]):
    root: Annotated[
        Literal["once", "session", "always", "deny"], Field(title="ApprovalChoice")
    ]


class AttachedImageResult(IncomingModel):
    name: str | None = None
    width: int | None = None
    height: int | None = None
    token_estimate: int | None = None
    attached: bool
    path: str | None = None
    count: int | None = None
    remainder: str | None = None
    text: str | None = None
    bytes: int | None = None
    message: str | None = None


class CanonicalClientIdentity(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str
    version: str | None = None
    kind: str | None = None


class CanonicalSessionRef(IncomingModel):
    profile_id: str
    session_id: str


class CanonicalVoiceStopped(IncomingModel):
    voice_stopped: Literal[True]


class CatalogAppState(
    RootModel[Literal["present", "missing_app", "app_not_running", "unknown"]]
):
    root: Annotated[
        Literal["present", "missing_app", "app_not_running", "unknown"],
        Field(
            description="The desktop app a catalog plugin drives, from its ``hermes_platform`` declaration.",
            title="CatalogAppState",
        ),
    ]


class CatalogApproved(IncomingModel):
    force: bool
    enable: bool
    ref: str | None = None


class CatalogScan(IncomingModel):
    status: Annotated[
        Literal["passed", "warnings", "failed"], Field(title="CatalogScanStatus")
    ]
    summary: str


class CatalogScanStatus(RootModel[Literal["passed", "warnings", "failed"]]):
    root: Annotated[
        Literal["passed", "warnings", "failed"], Field(title="CatalogScanStatus")
    ]


class CatalogServerError(IncomingModel):
    name: str
    error: str


class CatalogTier(RootModel[Literal["official", "verified", "community"]]):
    root: Annotated[
        Literal["official", "verified", "community"], Field(title="CatalogTier")
    ]


class ChangeSignalPayload(IncomingModel):
    pass


class ClarifyLockStatus(RootModel[Literal["ok", "expired"]]):
    root: Annotated[Literal["ok", "expired"], Field(title="ClarifyLockStatus")]


class ConnectionDisplay(IncomingModel):
    suggested: Annotated[list[str], Field(title="Suggested")]


class ConnectionSettleReason(
    RootModel[Literal["all_resolved", "continue", "deadline", "interrupt"]]
):
    root: Annotated[
        Literal["all_resolved", "continue", "deadline", "interrupt"],
        Field(
            description="``tools/connectors/contract.py::SettleReason``.",
            title="ConnectionSettleReason",
        ),
    ]


class ConnectionTargetAction(
    RootModel[Literal["authorize", "connect", "enable", "install", "reconnect"]]
):
    root: Annotated[
        Literal["authorize", "connect", "enable", "install", "reconnect"],
        Field(title="ConnectionTargetAction"),
    ]


class ConnectionTargetEnvField(IncomingModel):
    name: str
    required: bool
    secret: bool
    default: str
    prompt: str | None = None


class ConnectionTargetKind(RootModel[Literal["connector", "mcp", "plugin", "skill"]]):
    root: Annotated[
        Literal["connector", "mcp", "plugin", "skill"],
        Field(title="ConnectionTargetKind"),
    ]


class ConnectionTargetLaunch(IncomingModel):
    kind: Annotated[
        Literal["remote", "stdio"], Field(title="ConnectionTargetLaunchKind")
    ]
    target: str
    env: Annotated[list[str] | None, Field(title="Env")] = None
    cwd: str | None = None


class ConnectionTargetLaunchKind(RootModel[Literal["remote", "stdio"]]):
    root: Annotated[
        Literal["remote", "stdio"], Field(title="ConnectionTargetLaunchKind")
    ]


class ConnectionTargetState(
    RootModel[
        Literal[
            "pending",
            "initiated",
            "connected",
            "skipped",
            "failed",
            "expired",
            "not_connected",
        ]
    ]
):
    root: Annotated[
        Literal[
            "pending",
            "initiated",
            "connected",
            "skipped",
            "failed",
            "expired",
            "not_connected",
        ],
        Field(
            description="``tools/connectors/contract.py::TargetState``.",
            title="ConnectionTargetState",
        ),
    ]


class DispatchType(
    RootModel[Literal["exec", "alias", "plugin", "send", "skill", "prefill"]]
):
    root: Annotated[
        Literal["exec", "alias", "plugin", "send", "skill", "prefill"],
        Field(
            description="``apps/shared/src/slash.ts::parseCommandDispatch`` branches on this.",
            title="DispatchType",
        ),
    ]


class InstallPhase(
    RootModel[Literal["downloading", "python_packages", "loading_tools"]]
):
    root: Annotated[
        Literal["downloading", "python_packages", "loading_tools"],
        Field(
            description="The slow steps of an install, as ids; the desktop catalog card words them in its own language.",
            title="InstallPhase",
        ),
    ]


class McpServerStatus(IncomingModel):
    name: str = ""
    status: str | None = None
    tool_count: int | None = None
    error: str | None = None


class OkResult(IncomingModel):
    ok: bool = True


class PendingApproval(IncomingModel):
    request_id: str | None = None
    command: str | None = None
    description: str | None = None
    pattern_key: str | None = None
    pattern_keys: Annotated[list[str] | None, Field(title="Pattern Keys")] = None
    allow_permanent: bool | None = None
    allow_session: bool | None = None
    smart_denied: bool | None = None
    choices: Annotated[list[str] | None, Field(title="Choices")] = None
    tool_name: str | None = None


class PlanGauge(IncomingModel):
    id: str
    label: str
    used_bp: int
    resets_at_ms: int | None = None


class PlanUsageGauge(IncomingModel):
    label: str
    left_fraction: float
    style: str
    resets_at_ms: int | None = None
    scope: str = "all"
    title: str = ""


class PluginRpcParams(IncomingModel):
    session_id: str | None = None


class ProfileParams(RequestParams):
    profile: str | None = None


class ProjectRef(IncomingModel):
    id: str
    slug: str
    name: str
    primary_path: str | None = None


class PromptResponseResult(IncomingModel):
    status: Literal["resolved", "already_resolved"]
    prompt_id: str


class ReadRangeRequestParams(IncomingModel):
    session_id: str
    start: int | None = None
    count: int | None = None


class SessionOwner(BaseModel):
    model_config = ConfigDict(extra="forbid")
    type: Literal[OwnerType.SESSION]
    session_id: Annotated[str, Field(min_length=1)]


class SessionParams(RequestParams):
    session_id: str
    profile: str | None = None


class SideAgentCompletePayload(IncomingModel):
    task_id: str
    text: str
    question: str | None = None


class SkinPayload(IncomingModel):
    name: str = ""
    description: str = ""
    colors: dict[str, str] | MISSING = MISSING
    light_colors: dict[str, str] | MISSING = MISSING
    dark_colors: dict[str, str] | MISSING = MISSING
    branding: dict[str, str] | MISSING = MISSING
    banner_logo: str = ""
    banner_hero: str = ""
    tool_prefix: str = ""
    help_header: str = ""


class StreamDeltaPayload(IncomingModel):
    text: str
    rendered: str | None = None
    verbose: bool | None = None


class TaskIdResult(IncomingModel):
    task_id: str


class ToolLabel(IncomingModel):
    kind: Annotated[
        Literal["connector", "mcp", "tool"],
        Field(
            description="Which surface one inner call of a bridged ``tool_call`` runs on.",
            title="ToolLabelKind",
        ),
    ]
    app: str
    action: str
    emoji: str
    text: str
    name: str
    preview: str = ""


class ToolLabelKind(RootModel[Literal["connector", "mcp", "tool"]]):
    root: Annotated[
        Literal["connector", "mcp", "tool"],
        Field(
            description="Which surface one inner call of a bridged ``tool_call`` runs on.",
            title="ToolLabelKind",
        ),
    ]


class ToolsetRow(IncomingModel):
    name: str
    description: str
    tool_count: int
    enabled: bool
    tools: Annotated[list[str] | None, Field(title="Tools")] = None


class ToolsetsListResult(IncomingModel):
    toolsets: Annotated[list[ToolsetRow], Field(title="Toolsets")]


class UndoRollbackHint(IncomingModel):
    files: Annotated[list[str] | MISSING, Field(title="Files")] = MISSING
    text: str


class Usage(IncomingModel):
    model: str = ""
    input: int = 0
    output: int = 0
    reasoning: int = 0
    prompt: int = 0
    completion: int = 0
    total: int = 0
    calls: int = 0
    compressions: int | None = None
    context_used: int | None = None
    context_max: int | None = None
    context_percent: int | None = None
    context_source: str | None = None
    context_estimated: bool | None = None
    cache_hit_pct: int | None = None
    cache_read: int | None = None
    cache_write: int | None = None
    avg_latency_s: float | None = None
    avg_tps: float | None = None
    active_subagents: int | None = None
    dev_credits_spent_micros: int | None = None
    cost_usd: float | None = None
    cost_status: str | None = None
    plan_gauge: PlanGauge | None = None


class UsageBar(IncomingModel):
    kind: Annotated[Literal["plan", "topup"], Field(title="UsageBarKind")]
    remaining_display: str
    total_display: str
    spent_display: str
    pct_used: int | None = None
    fill_fraction: float


class UsageBarKind(RootModel[Literal["plan", "topup"]]):
    root: Annotated[Literal["plan", "topup"], Field(title="UsageBarKind")]


class UsageModel(IncomingModel):
    ok: bool | None = None
    available: bool
    status: str | None = None
    plan_name: str | None = None
    renews_at: str | None = None
    renews_display: str | None = None
    subscription_remaining_display: str | None = None
    topup_remaining_display: str | None = None
    total_spendable_display: str | None = None
    has_topup: bool | None = None
    plan_bar: UsageBar | None = None
    topup_bar: UsageBar | None = None


class ValueResult(BaseModel):
    model_config = ConfigDict(extra="forbid")
    value: str


class FieldSessionScoped(RequestParams):
    session_id: str | None = None


class ConnectorErrorReason(
    RootModel[
        Literal[
            "INVALID_PARAMS",
            "NOT_OWNER",
            "UNSUPPORTED_RUNTIME",
            "CONNECTOR_REQUEST_FAILED",
            "INVALID_CONNECTOR_RESPONSE",
            "UNKNOWN_TARGET",
            "LINK_STILL_VALID",
            "REISSUE_REFUSED",
            "UNKNOWN_OPERATION",
            "INVALID_ANSWER",
            "NEEDS_NOUS_AUTH",
            "CONNECTOR_NOT_FOUND",
            "TOOLS_UNAVAILABLE",
            "CONNECTORS_UNAVAILABLE",
            "CATALOG_UNAVAILABLE",
            "ACCOUNTS_UNAVAILABLE",
            "CONNECTION_NOT_FOUND",
            "POLICY_UNAVAILABLE",
            "POLICY_CONFLICT",
            "FORBIDDEN_SCOPE",
            "ORG_REQUIRED",
            "ORG_ACCESS_DENIED",
            "INVALID_POLICY",
            "ALIAS_TAKEN",
        ]
    ]
):
    root: Literal[
        "INVALID_PARAMS",
        "NOT_OWNER",
        "UNSUPPORTED_RUNTIME",
        "CONNECTOR_REQUEST_FAILED",
        "INVALID_CONNECTOR_RESPONSE",
        "UNKNOWN_TARGET",
        "LINK_STILL_VALID",
        "REISSUE_REFUSED",
        "UNKNOWN_OPERATION",
        "INVALID_ANSWER",
        "NEEDS_NOUS_AUTH",
        "CONNECTOR_NOT_FOUND",
        "TOOLS_UNAVAILABLE",
        "CONNECTORS_UNAVAILABLE",
        "CATALOG_UNAVAILABLE",
        "ACCOUNTS_UNAVAILABLE",
        "CONNECTION_NOT_FOUND",
        "POLICY_UNAVAILABLE",
        "POLICY_CONFLICT",
        "FORBIDDEN_SCOPE",
        "ORG_REQUIRED",
        "ORG_ACCESS_DENIED",
        "INVALID_POLICY",
        "ALIAS_TAKEN",
    ]


class AdmissionStatus(IncomingModel):
    admission_id: str
    ref: CanonicalSessionRef
    sequence: int
    status: Literal["queued", "started", "unknown", "terminal"]
    outcome: str | None
    authority_epoch: int
    execution_generation: int | None


class ConnectionOperationTarget(IncomingModel):
    name: str
    kind: Annotated[
        Literal["connector", "mcp", "plugin", "skill"],
        Field(title="ConnectionTargetKind"),
    ]
    action: Annotated[
        Literal["authorize", "connect", "enable", "install", "reconnect"],
        Field(title="ConnectionTargetAction"),
    ]
    state: Annotated[
        Literal[
            "pending",
            "initiated",
            "connected",
            "skipped",
            "failed",
            "expired",
            "not_connected",
        ],
        Field(
            description="``tools/connectors/contract.py::TargetState``.",
            title="ConnectionTargetState",
        ),
    ]
    resolved: bool | None = None
    detail: str | None = None
    instructions: str | None = None
    discovery_error: str | None = None
    connect_url: str | None = None
    connection_id: str | None = None
    alias: str | None = None
    attempt: str | None = None
    required_env: Annotated[
        list[ConnectionTargetEnvField] | None, Field(title="Required Env")
    ] = None
    launch: ConnectionTargetLaunch | None = None
    tools: Annotated[list[str] | None, Field(title="Tools")] = None
    hint: str | None = None
    display: str | None = None
    description: str | None = None
    tier: Literal["official", "verified", "community"] | None = None
    platforms: Annotated[list[str] | None, Field(title="Platforms")] = None
    repo: str | None = None
    sha: str | None = None
    subdir: str | None = None
    scan: CatalogScan | None = None
    requires_hermes: str | None = None
    has_desktop_half: bool | None = None
    target_profile: str | None = None
    app_state: (
        Literal["present", "missing_app", "app_not_running", "unknown"] | None
    ) = None
    skill: str | None = None
    phase: Literal["downloading", "python_packages", "loading_tools"] | None = None
    approved: CatalogApproved | None = None
    enabled: bool | None = None
    missing_env: Annotated[list[str] | None, Field(title="Missing Env")] = None
    server_errors: Annotated[
        list[CatalogServerError] | None, Field(title="Server Errors")
    ] = None
    already_installed: bool | None = None
    upstream_repo: str | None = None


class ConnectionRequestPayload(IncomingModel):
    op_id: str
    seq: int
    deadline_at: float
    timeout_seconds: float
    targets: Annotated[list[ConnectionOperationTarget], Field(title="Targets")]
    tool_call_id: str | None = None
    display: ConnectionDisplay | None = None


class PlanUsage(IncomingModel):
    kind: str
    plan: str | None = None
    gauges: Annotated[list[PlanUsageGauge] | MISSING, Field(title="Gauges")] = MISSING
    top_tier_model_ids: Annotated[
        list[str] | MISSING, Field(title="Top Tier Model Ids")
    ] = MISSING
    subscription_model_ids: Annotated[
        list[str] | MISSING, Field(title="Subscription Model Ids")
    ] = MISSING
    featured_model_ids: Annotated[
        list[str] | MISSING, Field(title="Featured Model Ids")
    ] = MISSING
    paused_reason: str | None = None
    credits_pay: bool | None = None


class SessionLiveInfo(IncomingModel):
    model: str = ""
    provider: str = ""
    reasoning_effort: str = ""
    reasoning_effort_wire: str = ""
    service_tier: str = ""
    fast: bool = False
    yolo: bool = False
    approval_mode: str = "manual"
    tools: dict[str, list[str]] | MISSING = MISSING
    skills: dict[str, list[str]] | MISSING = MISSING
    cwd: str = ""
    branch: str | None = None
    project: ProjectRef | None = None
    terminal_backend: str = ""
    personality: str = ""
    running: bool = False
    turn_started_at: float | None = None
    title: str = ""
    stored_session_id: str = ""
    desktop_contract: int | str | None = None
    version: str = ""
    release_date: str = ""
    update_behind: Any = None
    update_command: str = ""
    usage: Usage | None = None
    profile_name: str | None = None
    mcp_servers: Annotated[
        list[McpServerStatus] | MISSING, Field(title="Mcp Servers")
    ] = MISSING
    system_prompt: str | None = None
    credential_warning: str | None = None
    lazy: bool | None = None
