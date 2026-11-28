# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from ._missing import MISSING


class AccountOwner(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    type: Annotated[Literal["account"], Field(title="Type")]


class ApprovalChoice(RootModel[Literal["once", "session", "always", "deny"]]):
    root: Annotated[
        Literal["once", "session", "always", "deny"], Field(title="ApprovalChoice")
    ]


class AttachedImageResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str | None, Field(title="Name")] = None
    width: Annotated[int | None, Field(title="Width")] = None
    height: Annotated[int | None, Field(title="Height")] = None
    token_estimate: Annotated[int | None, Field(title="Token Estimate")] = None
    attached: Annotated[bool, Field(title="Attached")]
    path: Annotated[str | None, Field(title="Path")] = None
    count: Annotated[int | None, Field(title="Count")] = None
    remainder: Annotated[str | None, Field(title="Remainder")] = None
    text: Annotated[str | None, Field(title="Text")] = None
    bytes: Annotated[int | None, Field(title="Bytes")] = None
    message: Annotated[str | None, Field(title="Message")] = None


class CanonicalClientIdentity(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    name: Annotated[str, Field(title="Name")]
    version: Annotated[str | None, Field(title="Version")] = None
    kind: Annotated[str | None, Field(title="Kind")] = None


class CanonicalSessionRef(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    profile_id: Annotated[str, Field(title="Profile Id")]
    session_id: Annotated[str, Field(title="Session Id")]


class CanonicalVoiceStopped(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    voice_stopped: Annotated[Literal[True], Field(title="Voice Stopped")]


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


class CatalogApproved(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    force: Annotated[bool, Field(title="Force")]
    enable: Annotated[bool, Field(title="Enable")]
    ref: Annotated[str | None, Field(title="Ref")] = None


class CatalogScan(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    status: Annotated[
        Literal["passed", "warnings", "failed"], Field(title="CatalogScanStatus")
    ]
    summary: Annotated[str, Field(title="Summary")]


class CatalogScanStatus(RootModel[Literal["passed", "warnings", "failed"]]):
    root: Annotated[
        Literal["passed", "warnings", "failed"], Field(title="CatalogScanStatus")
    ]


class CatalogServerError(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    error: Annotated[str, Field(title="Error")]


class CatalogTier(RootModel[Literal["official", "verified", "community"]]):
    root: Annotated[
        Literal["official", "verified", "community"], Field(title="CatalogTier")
    ]


class ChangeSignalPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )


class ClarifyLockStatus(RootModel[Literal["ok", "expired"]]):
    root: Annotated[Literal["ok", "expired"], Field(title="ClarifyLockStatus")]


class ConnectionDisplay(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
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


class ConnectionTargetEnvField(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    required: Annotated[bool, Field(title="Required")]
    secret: Annotated[bool, Field(title="Secret")]
    default: Annotated[str, Field(title="Default")]
    prompt: Annotated[str | None, Field(title="Prompt")] = None


class ConnectionTargetKind(RootModel[Literal["connector", "mcp", "plugin", "skill"]]):
    root: Annotated[
        Literal["connector", "mcp", "plugin", "skill"],
        Field(title="ConnectionTargetKind"),
    ]


class ConnectionTargetLaunch(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    kind: Annotated[
        Literal["remote", "stdio"], Field(title="ConnectionTargetLaunchKind")
    ]
    target: Annotated[str, Field(title="Target")]
    env: Annotated[list[str] | None, Field(title="Env")] = None
    cwd: Annotated[str | None, Field(title="Cwd")] = None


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


class McpServerStatus(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")] = ""
    status: Annotated[str | None, Field(title="Status")] = None
    tool_count: Annotated[int | None, Field(title="Tool Count")] = None
    error: Annotated[str | None, Field(title="Error")] = None


class OkResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")] = True


class PendingApproval(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    request_id: Annotated[str | None, Field(title="Request Id")] = None
    command: Annotated[str | None, Field(title="Command")] = None
    description: Annotated[str | None, Field(title="Description")] = None
    pattern_key: Annotated[str | None, Field(title="Pattern Key")] = None
    pattern_keys: Annotated[list[str] | None, Field(title="Pattern Keys")] = None
    allow_permanent: Annotated[bool | None, Field(title="Allow Permanent")] = None
    allow_session: Annotated[bool | None, Field(title="Allow Session")] = None
    smart_denied: Annotated[bool | None, Field(title="Smart Denied")] = None
    choices: Annotated[list[str] | None, Field(title="Choices")] = None
    tool_name: Annotated[str | None, Field(title="Tool Name")] = None


class PlanGauge(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    label: Annotated[str, Field(title="Label")]
    used_bp: Annotated[int, Field(title="Used Bp")]
    resets_at_ms: Annotated[int | None, Field(title="Resets At Ms")] = None


class PlanUsageGauge(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    label: Annotated[str, Field(title="Label")]
    left_fraction: Annotated[float, Field(title="Left Fraction")]
    style: Annotated[str, Field(title="Style")]
    resets_at_ms: Annotated[int | None, Field(title="Resets At Ms")] = None
    scope: Annotated[str, Field(title="Scope")] = "all"
    title: Annotated[str, Field(title="Title")] = ""


class PluginRpcParams(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str | None, Field(title="Session Id")] = None


class ProfileParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None


class ProjectRef(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    slug: Annotated[str, Field(title="Slug")]
    name: Annotated[str, Field(title="Name")]
    primary_path: Annotated[str | None, Field(title="Primary Path")] = None


class PromptResponseResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    status: Annotated[Literal["resolved", "already_resolved"], Field(title="Status")]
    prompt_id: Annotated[str, Field(title="Prompt Id")]


class ReadRangeRequestParams(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    start: Annotated[int | None, Field(title="Start")] = None
    count: Annotated[int | None, Field(title="Count")] = None


class SessionOwner(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    type: Annotated[Literal["session"], Field(title="Type")]
    session_id: Annotated[str, Field(min_length=1, title="Session Id")]


class SessionParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class SideAgentCompletePayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    task_id: Annotated[str, Field(title="Task Id")]
    text: Annotated[str, Field(title="Text")]
    question: Annotated[str | None, Field(title="Question")] = None


class SkinPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")] = ""
    description: Annotated[str, Field(title="Description")] = ""
    colors: Annotated[dict[str, str] | MISSING, Field(title="Colors")] = MISSING
    light_colors: Annotated[dict[str, str] | MISSING, Field(title="Light Colors")] = (
        MISSING
    )
    dark_colors: Annotated[dict[str, str] | MISSING, Field(title="Dark Colors")] = (
        MISSING
    )
    branding: Annotated[dict[str, str] | MISSING, Field(title="Branding")] = MISSING
    banner_logo: Annotated[str, Field(title="Banner Logo")] = ""
    banner_hero: Annotated[str, Field(title="Banner Hero")] = ""
    tool_prefix: Annotated[str, Field(title="Tool Prefix")] = ""
    help_header: Annotated[str, Field(title="Help Header")] = ""


class StreamDeltaPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    text: Annotated[str, Field(title="Text")]
    rendered: Annotated[str | None, Field(title="Rendered")] = None
    verbose: Annotated[bool | None, Field(title="Verbose")] = None


class TaskIdResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    task_id: Annotated[str, Field(title="Task Id")]


class ToolLabel(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    kind: Annotated[
        Literal["connector", "mcp", "tool"],
        Field(
            description="Which surface one inner call of a bridged ``tool_call`` runs on.",
            title="ToolLabelKind",
        ),
    ]
    app: Annotated[str, Field(title="App")]
    action: Annotated[str, Field(title="Action")]
    emoji: Annotated[str, Field(title="Emoji")]
    text: Annotated[str, Field(title="Text")]
    name: Annotated[str, Field(title="Name")]
    preview: Annotated[str, Field(title="Preview")] = ""


class ToolLabelKind(RootModel[Literal["connector", "mcp", "tool"]]):
    root: Annotated[
        Literal["connector", "mcp", "tool"],
        Field(
            description="Which surface one inner call of a bridged ``tool_call`` runs on.",
            title="ToolLabelKind",
        ),
    ]


class ToolsetRow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    description: Annotated[str, Field(title="Description")]
    tool_count: Annotated[int, Field(title="Tool Count")]
    enabled: Annotated[bool, Field(title="Enabled")]
    tools: Annotated[list[str] | None, Field(title="Tools")] = None


class ToolsetsListResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    toolsets: Annotated[list[ToolsetRow], Field(title="Toolsets")]


class UndoRollbackHint(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    files: Annotated[list[str] | MISSING, Field(title="Files")] = MISSING
    text: Annotated[str, Field(title="Text")]


class Usage(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    model: Annotated[str, Field(title="Model")] = ""
    input: Annotated[int, Field(title="Input")] = 0
    output: Annotated[int, Field(title="Output")] = 0
    reasoning: Annotated[int, Field(title="Reasoning")] = 0
    prompt: Annotated[int, Field(title="Prompt")] = 0
    completion: Annotated[int, Field(title="Completion")] = 0
    total: Annotated[int, Field(title="Total")] = 0
    calls: Annotated[int, Field(title="Calls")] = 0
    compressions: Annotated[int | None, Field(title="Compressions")] = None
    context_used: Annotated[int | None, Field(title="Context Used")] = None
    context_max: Annotated[int | None, Field(title="Context Max")] = None
    context_percent: Annotated[int | None, Field(title="Context Percent")] = None
    context_source: Annotated[str | None, Field(title="Context Source")] = None
    context_estimated: Annotated[bool | None, Field(title="Context Estimated")] = None
    cache_hit_pct: Annotated[int | None, Field(title="Cache Hit Pct")] = None
    cache_read: Annotated[int | None, Field(title="Cache Read")] = None
    cache_write: Annotated[int | None, Field(title="Cache Write")] = None
    avg_latency_s: Annotated[float | None, Field(title="Avg Latency S")] = None
    avg_tps: Annotated[float | None, Field(title="Avg Tps")] = None
    active_subagents: Annotated[int | None, Field(title="Active Subagents")] = None
    dev_credits_spent_micros: Annotated[
        int | None, Field(title="Dev Credits Spent Micros")
    ] = None
    cost_usd: Annotated[float | None, Field(title="Cost Usd")] = None
    cost_status: Annotated[str | None, Field(title="Cost Status")] = None
    plan_gauge: PlanGauge | None = None


class UsageBar(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    kind: Annotated[Literal["plan", "topup"], Field(title="UsageBarKind")]
    remaining_display: Annotated[str, Field(title="Remaining Display")]
    total_display: Annotated[str, Field(title="Total Display")]
    spent_display: Annotated[str, Field(title="Spent Display")]
    pct_used: Annotated[int | None, Field(title="Pct Used")] = None
    fill_fraction: Annotated[float, Field(title="Fill Fraction")]


class UsageBarKind(RootModel[Literal["plan", "topup"]]):
    root: Annotated[Literal["plan", "topup"], Field(title="UsageBarKind")]


class UsageModel(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool | None, Field(title="Ok")] = None
    available: Annotated[bool, Field(title="Available")]
    status: Annotated[str | None, Field(title="Status")] = None
    plan_name: Annotated[str | None, Field(title="Plan Name")] = None
    renews_at: Annotated[str | None, Field(title="Renews At")] = None
    renews_display: Annotated[str | None, Field(title="Renews Display")] = None
    subscription_remaining_display: Annotated[
        str | None, Field(title="Subscription Remaining Display")
    ] = None
    topup_remaining_display: Annotated[
        str | None, Field(title="Topup Remaining Display")
    ] = None
    total_spendable_display: Annotated[
        str | None, Field(title="Total Spendable Display")
    ] = None
    has_topup: Annotated[bool | None, Field(title="Has Topup")] = None
    plan_bar: UsageBar | None = None
    topup_bar: UsageBar | None = None


class ValueResult(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    value: Annotated[str, Field(title="Value")]


class FieldSessionScoped(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str | None, Field(title="Session Id")] = None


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


class AdmissionStatus(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    admission_id: Annotated[str, Field(title="Admission Id")]
    ref: CanonicalSessionRef
    sequence: Annotated[int, Field(title="Sequence")]
    status: Annotated[
        Literal["queued", "started", "unknown", "terminal"], Field(title="Status")
    ]
    outcome: Annotated[str | None, Field(title="Outcome")]
    authority_epoch: Annotated[int, Field(title="Authority Epoch")]
    execution_generation: Annotated[int | None, Field(title="Execution Generation")]


class ConnectionOperationTarget(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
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
    resolved: Annotated[bool | None, Field(title="Resolved")] = None
    detail: Annotated[str | None, Field(title="Detail")] = None
    instructions: Annotated[str | None, Field(title="Instructions")] = None
    discovery_error: Annotated[str | None, Field(title="Discovery Error")] = None
    connect_url: Annotated[str | None, Field(title="Connect Url")] = None
    connection_id: Annotated[str | None, Field(title="Connection Id")] = None
    alias: Annotated[str | None, Field(title="Alias")] = None
    attempt: Annotated[str | None, Field(title="Attempt")] = None
    required_env: Annotated[
        list[ConnectionTargetEnvField] | None, Field(title="Required Env")
    ] = None
    launch: ConnectionTargetLaunch | None = None
    tools: Annotated[list[str] | None, Field(title="Tools")] = None
    hint: Annotated[str | None, Field(title="Hint")] = None
    display: Annotated[str | None, Field(title="Display")] = None
    description: Annotated[str | None, Field(title="Description")] = None
    tier: Literal["official", "verified", "community"] | None = None
    platforms: Annotated[list[str] | None, Field(title="Platforms")] = None
    repo: Annotated[str | None, Field(title="Repo")] = None
    sha: Annotated[str | None, Field(title="Sha")] = None
    subdir: Annotated[str | None, Field(title="Subdir")] = None
    scan: CatalogScan | None = None
    requires_hermes: Annotated[str | None, Field(title="Requires Hermes")] = None
    has_desktop_half: Annotated[bool | None, Field(title="Has Desktop Half")] = None
    target_profile: Annotated[str | None, Field(title="Target Profile")] = None
    app_state: (
        Literal["present", "missing_app", "app_not_running", "unknown"] | None
    ) = None
    skill: Annotated[str | None, Field(title="Skill")] = None
    phase: Literal["downloading", "python_packages", "loading_tools"] | None = None
    approved: CatalogApproved | None = None
    enabled: Annotated[bool | None, Field(title="Enabled")] = None
    missing_env: Annotated[list[str] | None, Field(title="Missing Env")] = None
    server_errors: Annotated[
        list[CatalogServerError] | None, Field(title="Server Errors")
    ] = None
    already_installed: Annotated[bool | None, Field(title="Already Installed")] = None
    upstream_repo: Annotated[str | None, Field(title="Upstream Repo")] = None


class ConnectionRequestPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    op_id: Annotated[str, Field(title="Op Id")]
    seq: Annotated[int, Field(title="Seq")]
    deadline_at: Annotated[float, Field(title="Deadline At")]
    timeout_seconds: Annotated[float, Field(title="Timeout Seconds")]
    targets: Annotated[list[ConnectionOperationTarget], Field(title="Targets")]
    tool_call_id: Annotated[str | None, Field(title="Tool Call Id")] = None
    display: ConnectionDisplay | None = None


class PlanUsage(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    kind: Annotated[str, Field(title="Kind")]
    plan: Annotated[str | None, Field(title="Plan")] = None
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
    paused_reason: Annotated[str | None, Field(title="Paused Reason")] = None
    credits_pay: Annotated[bool | None, Field(title="Credits Pay")] = None


class SessionLiveInfo(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    model: Annotated[str, Field(title="Model")] = ""
    provider: Annotated[str, Field(title="Provider")] = ""
    reasoning_effort: Annotated[str, Field(title="Reasoning Effort")] = ""
    reasoning_effort_wire: Annotated[str, Field(title="Reasoning Effort Wire")] = ""
    service_tier: Annotated[str, Field(title="Service Tier")] = ""
    fast: Annotated[bool, Field(title="Fast")] = False
    yolo: Annotated[bool, Field(title="Yolo")] = False
    approval_mode: Annotated[str, Field(title="Approval Mode")] = "manual"
    tools: Annotated[dict[str, list[str]] | MISSING, Field(title="Tools")] = MISSING
    skills: Annotated[dict[str, list[str]] | MISSING, Field(title="Skills")] = MISSING
    cwd: Annotated[str, Field(title="Cwd")] = ""
    branch: Annotated[str | None, Field(title="Branch")] = None
    project: ProjectRef | None = None
    terminal_backend: Annotated[str, Field(title="Terminal Backend")] = ""
    personality: Annotated[str, Field(title="Personality")] = ""
    running: Annotated[bool, Field(title="Running")] = False
    turn_started_at: Annotated[float | None, Field(title="Turn Started At")] = None
    title: Annotated[str, Field(title="Title")] = ""
    stored_session_id: Annotated[str, Field(title="Stored Session Id")] = ""
    desktop_contract: Annotated[int | str | None, Field(title="Desktop Contract")] = (
        None
    )
    version: Annotated[str, Field(title="Version")] = ""
    release_date: Annotated[str, Field(title="Release Date")] = ""
    update_behind: Annotated[Any, Field(title="Update Behind")] = None
    update_command: Annotated[str, Field(title="Update Command")] = ""
    usage: Usage | None = None
    profile_name: Annotated[str | None, Field(title="Profile Name")] = None
    mcp_servers: Annotated[
        list[McpServerStatus] | MISSING, Field(title="Mcp Servers")
    ] = MISSING
    system_prompt: Annotated[str | None, Field(title="System Prompt")] = None
    credential_warning: Annotated[str | None, Field(title="Credential Warning")] = None
    lazy: Annotated[bool | None, Field(title="Lazy")] = None
