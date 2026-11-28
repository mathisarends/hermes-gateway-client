# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams
from hermes_gateway_client.domains.models import (
    CanonicalClientIdentity,
    CanonicalSessionRef,
    CanonicalVoiceStopped,
    ConnectionRequestPayload,
    McpServerStatus,
    PendingApproval,
    PlanGauge,
    ProjectRef,
    SessionLiveInfo,
    ToolLabel,
    UndoRollbackHint,
    Usage,
)


class WaitBarrierType(StrEnum):
    PID = "pid"
    SESSION = "session"
    UNTIL = "until"


class AutoContinue(IncomingModel):
    attempt: int
    interrupted_at: float


class CanonicalClientLabel(IncomingModel):
    name: str
    version: str | None = None
    kind: str | None = None


class CanonicalControlParams(RequestParams):
    profile: str | None = None
    session_id: str
    execution_generation: int


class CanonicalCorrectionAck(IncomingModel):
    status: Literal["queued", "redirected", "rejected"]
    text: str
    execution_generation: int
    authority_epoch: int
    delivered: Literal[False] | None = None


class CanonicalCorrectionParams(RequestParams):
    profile: str | None = None
    session_id: str
    execution_generation: int
    text: str


class CanonicalCreateParams(RequestParams):
    profile: str | None = None
    request_id: str | None = None
    source: Literal["cli", "tui", "gui", "acp", "tool", "oneshot"] = "cli"
    cwd: str | None = None
    row_cwd: str | None = None
    model: str | None = None
    provider: str | None = None
    base_url: str | None = None
    api_key: str | None = None
    toolsets: Annotated[list[str] | None, Field(title="Toolsets")] = None
    reasoning: str | None = None
    max_turns: int | str | None = None
    ignore_rules: bool = False
    yolo: bool = False
    safe_mode: bool = False
    ignore_user_config: bool = False
    skills: Annotated[list[str] | None, Field(title="Skills")] = None
    checkpoints: bool = False
    accept_hooks: bool = False
    pass_session_id: bool = False
    editor: Annotated[dict[str, Any] | None, Field(title="Editor")] = None
    title: str | None = None
    hidden: bool = False
    follow_profile_config: bool | None = None
    service_tier: str | None = None
    cwd_explicit: bool | None = None
    run_budget: float | None = None
    verbose: bool = False
    client_env: Annotated[dict[str, str] | None, Field(title="Client Env")] = None
    client: CanonicalClientIdentity | None = None


class CanonicalEventsParams(RequestParams):
    profile: str | None = None
    session_id: str
    last_sequence: int = 0
    last_seen: int = 0
    replay_epoch: str | None = None


class CanonicalListParams(RequestParams):
    profile: str | None = None
    scope: Literal["live", "stored"] = "live"
    limit: int = 200
    title: str | None = None
    include_hidden: bool = False
    workspace: str | None = None
    picker: bool = False
    query: str | None = None
    cursor: str | None = None


class CanonicalPendingPrompt(IncomingModel):
    kind: Literal["approval", "clarify"]
    prompt_id: str
    execution_generation: int
    choices: Annotated[list[str], Field(title="Choices")]
    command: str | None = None
    description: str | None = None
    edit: Annotated[dict[str, Any] | None, Field(title="Edit")] = None
    question: str | None = None
    multi_select: bool | None = None
    timeout_s: int | None = None


class CanonicalReplayEvent(IncomingModel):
    type: str
    session_id: str
    payload: dict[str, Any]
    replay_epoch: str
    seq: int
    authority_epoch: int | None = None
    execution_generation: int | None = None
    admission_id: str | None = None


class CanonicalResumeParams(RequestParams):
    profile: str | None = None
    session_id: str = ""
    title: str | None = None
    latest: Literal["cli", "tui"] | None = None
    workspace: str | None = None
    source: str | None = None
    editor: Annotated[dict[str, Any] | None, Field(title="Editor")] = None
    api_key: str | None = None
    defer_history: bool = False
    omit_messages: bool = False
    cols: int | None = None
    display_projection: bool = False


class CanonicalSessionInfoParams(RequestParams):
    session_id: str


class CanonicalSessionListRow(IncomingModel):
    session_id: str
    id: str
    title: str
    source: str | None
    started_at: float | None
    message_count: int
    running: bool
    model: str | None = None
    resolved_id: str | None = None
    root_title: str | None = None
    preview: str | None = None
    last_reply: str | None = None
    cwd: str | None = None
    git_branch: str | None = None
    workspace: str | None = None
    last_active_at: float | None = None
    pinned: bool | None = None


class CompressionSummary(IncomingModel):
    noop: bool = False
    aborted: bool = False
    refused_would_grow: bool | None = None
    fallback_used: bool | None = None
    headline: str = ""
    token_line: str = ""
    note: str | None = None


class ContextCategory(IncomingModel):
    color: str
    id: str
    label: str
    tokens: int


class ContextFileSource(IncomingModel):
    label: str
    path: str
    chars: int
    est_tokens: int
    loaded: bool
    status: str


class CorrectionStatus(RootModel[Literal["queued", "redirected", "rejected"]]):
    root: Annotated[
        Literal["queued", "redirected", "rejected"], Field(title="CorrectionStatus")
    ]


class ForeignSessionRow(IncomingModel):
    id: str
    source: Annotated[Literal["claude", "codex"], Field(title="ForeignSource")]
    label: str
    title: str = ""
    cwd: str | None = None
    mtime: float
    turn_count: int = 0
    excerpt: str = ""


class ForeignSource(RootModel[Literal["claude", "codex"]]):
    root: Annotated[Literal["claude", "codex"], Field(title="ForeignSource")]


class ForeignTurn(IncomingModel):
    role: str
    content: str


class GoalContractSnapshot(IncomingModel):
    outcome: str = ""
    verification: str = ""
    constraints: str = ""
    boundaries: str = ""
    stop_when: str = ""


class GoalGateSnapshot(IncomingModel):
    command: str
    timeout_seconds: int
    max_retries: int
    attempts: int
    last_exit_code: int | None = None


class HeartbeatSnapshot(IncomingModel):
    prompt: str
    status: str
    interval_seconds: int
    created_at: float
    last_fired_at: float
    fire_count: int


class InflightTurn(IncomingModel):
    assistant: str = ""
    streaming: bool = False
    user: str = ""
    display_kind: str | None = None
    display_metadata: Annotated[
        dict[str, Any] | None, Field(title="Display Metadata")
    ] = None
    corrections: Annotated[list[str] | None, Field(title="Corrections")] = None
    correction_offsets: Annotated[
        list[int] | None, Field(title="Correction Offsets")
    ] = None
    error: str | None = None
    status: str | None = None
    recoverable: bool | None = None
    error_surface: Annotated[dict[str, Any] | None, Field(title="Error Surface")] = None


class InterruptStatus(RootModel[Literal["interrupted", "not_interrupted"]]):
    root: Annotated[
        Literal["interrupted", "not_interrupted"], Field(title="InterruptStatus")
    ]


class LiveSessionStatus(
    RootModel[
        Literal["idle", "starting", "waiting", "working", "streaming", "resuming"]
    ]
):
    root: Annotated[
        Literal["idle", "starting", "waiting", "working", "streaming", "resuming"],
        Field(title="LiveSessionStatus"),
    ]


class LoopSnapshot(IncomingModel):
    prompt: str
    status: str
    mode: str
    interval_seconds: float
    current_delay: float
    times: int
    until: str
    max_ticks: int
    ticks_fired: int
    created_at: float
    last_fired_at: float
    next_due_at: float
    awaiting_response: bool
    deferred_by_goal: bool
    paused_reason: str | None = None
    last_stop_reason: str | None = None


class NousUsageBar(IncomingModel):
    kind: Literal["plan", "topup"]
    remaining_usd: float
    total_usd: float
    spent_usd: float = 0.0


class NousUsageDollars(IncomingModel):
    available: bool
    status: str = "free"
    plan_name: str | None = None
    renews_at: str | None = None
    renews_display: str | None = None
    subscription_remaining_usd: float | None = None
    topup_remaining_usd: float | None = None
    total_spendable_usd: float | None = None
    plan_bar: NousUsageBar | None = None
    topup_bar: NousUsageBar | None = None


class OpenRequestEntry(IncomingModel):
    id: str
    method: str
    params: dict[str, Any]


class PromptCacheWindow(IncomingModel):
    guaranteed_until: float | None
    estimated_until: float | None
    tier: str | None
    confidence: str
    reason: str
    refreshed_at: float | None = None
    coverage: dict[str, float] = {}
    warming_off: bool = False
    tier_pending: bool = False
    learned: str | None = None


class QueuedPrompt(IncomingModel):
    user: str


class ResumePhaseStatus(RootModel[Literal["loading", "complete", "failed"]]):
    root: Annotated[
        Literal["loading", "complete", "failed"], Field(title="ResumePhaseStatus")
    ]


class SeedMessage(BaseModel):
    model_config = ConfigDict(extra="forbid")
    role: str
    content: str | None = None
    text: str | None = None
    display_kind: str | None = None


class SessionAccountUsage(IncomingModel):
    lines: Annotated[list[str], Field(title="Lines")]
    nous_lines: Annotated[list[str], Field(title="Nous Lines")] = []
    nous_route: bool
    nous_usage: NousUsageDollars | None = None


class SessionAccountUsageParams(RequestParams):
    session_id: str


class SessionActivateParams(RequestParams):
    session_id: str
    profile: str | None = None
    cols: int | None = None
    omit_messages: bool = False


class SessionActiveItem(IncomingModel):
    current: bool
    id: str
    last_active: float
    message_count: int
    model: str
    preview: str
    session_key: str
    source: str | None = None
    started_at: float
    status: Annotated[
        Literal["idle", "starting", "waiting", "working", "streaming", "resuming"],
        Field(title="LiveSessionStatus"),
    ]
    title: str


class SessionActiveListParams(RequestParams):
    profile: str | None = None
    current_session_id: str | None = None


class SessionActiveListResult(IncomingModel):
    sessions: Annotated[list[SessionActiveItem], Field(title="Sessions")]


class SessionArchiveParams(RequestParams):
    session_id: str | None = None
    session_key: str | None = None
    archived: bool = True
    profile: str | None = None


class SessionArchiveResult(IncomingModel):
    archived: bool
    session_key: str


class SessionAutomationParams(RequestParams):
    session_id: str
    kind: Literal["goal", "loop", "heartbeat"]
    call: str
    args: Annotated[list[Any] | None, Field(title="Args")] = None
    kwargs: Annotated[dict[str, Any] | None, Field(title="Kwargs")] = None


class SessionAutomationResult(IncomingModel):
    state: str | None
    value: Any = None
    error: Annotated[dict[str, str] | None, Field(title="Error")] = None


class SessionBranchParams(RequestParams):
    session_id: str
    profile: str | None = None
    name: str | None = None
    count: int | None = None
    idempotency_key: str | None = None


class SessionBranchStoredParams(RequestParams):
    profile: str | None = None
    parent_session_id: Annotated[str, Field(min_length=1)]
    cols: int | None = None
    source: str | None = None
    cwd: str | None = None
    idempotency_key: str | None = None


class SessionBranchWholeParams(RequestParams):
    session_id: str
    profile: str | None = None
    name: str | None = None
    idempotency_key: str | None = None


class SessionCloseParams(RequestParams):
    session_id: str
    profile: str | None = None


class SessionCloseResult(IncomingModel):
    closed: bool
    messages: Annotated[list[str] | MISSING, Field(title="Messages")] = MISSING


class SessionCompressParams(RequestParams):
    session_id: str
    profile: str | None = None
    focus_topic: str | None = None


class SessionContextBreakdownParams(RequestParams):
    session_id: str
    profile: str | None = None


class SessionContextBreakdownResult(IncomingModel):
    categories: Annotated[list[ContextCategory], Field(title="Categories")]
    context_max: int
    context_percent: int
    context_used: int
    estimated_total: int
    context_estimated: bool
    context_source: str
    model: str
    context_files: Annotated[
        list[ContextFileSource], Field(title="Context Files", validate_default=True)
    ] = []
    prompt_cache: PromptCacheWindow | None = None


class SessionControlArgs(BaseModel):
    model_config = ConfigDict(extra="forbid")
    text: str | None = None
    index: int | None = None


class SessionControlDispatch(IncomingModel):
    type: str | None
    output: str | None
    notice: str | None
    message: str | None
    display: str | None


class SessionControlParams(RequestParams):
    profile: str | None = None
    session_id: str
    action: str
    args: SessionControlArgs | None = None


class SessionControlReadParams(RequestParams):
    profile: str | None = None
    session_id: str


class SessionCorrectionParams(RequestParams):
    session_id: str
    profile: str | None = None
    text: str


class SessionCorrectionResult(IncomingModel):
    status: Annotated[
        Literal["queued", "redirected", "rejected"], Field(title="CorrectionStatus")
    ]
    text: str


class SessionCreateParams(RequestParams):
    profile: str | None = None
    cols: int | None = None
    source: str | None = None
    cwd: str | None = None
    cwd_explicit: bool | None = None
    messages: Annotated[list[SeedMessage] | None, Field(title="Messages")] = None
    parent_session_id: str | None = None
    title: str | None = None
    model: str | None = None
    provider: str | None = None
    reasoning_effort: str | None = None
    fast: bool | None = None
    service_tier: str | None = None
    close_on_disconnect: bool = False
    hidden: bool = False
    room_plumbing: bool = False
    follow_profile_config: bool = False
    idempotency_key: str | None = None


class SessionCwdSetParams(RequestParams):
    session_id: str
    profile: str | None = None
    cwd: str


class SessionDeleteParams(RequestParams):
    session_id: str
    profile: str | None = None


class SessionDeleteResult(IncomingModel):
    deleted: str


class SessionDetachParams(RequestParams):
    session_id: str
    subscription_id: str
    end_reason: str | None = None


class SessionDetachResult(IncomingModel):
    session_id: str
    subscription_id: str
    detached: bool


class SessionEventsSinceParams(RequestParams):
    session_id: str
    profile: str | None = None
    last_seen: int | None = None
    replay_epoch: str | None = None


class SessionEventsSinceResult(IncomingModel):
    events: Annotated[list[dict[str, Any]], Field(title="Events")]
    latest_seq: int
    truncated: bool
    count: int
    epoch: str
    open_requests: Annotated[list[OpenRequestEntry], Field(title="Open Requests")]


class SessionEventsStatsParams(RequestParams):
    profile: str | None = None


class SessionEventsStatsResult(IncomingModel):
    sessions: int
    events: int
    bytes: int
    max_per_session: int
    max_bytes_per_session: int
    max_bytes_process: int


class SessionExportParams(RequestParams):
    session_id: str
    profile: str | None = None
    format: str = "json"
    redact: bool = False


class SessionExportResult(IncomingModel):
    format: str
    filename: str
    content: str


class SessionForeignIdParams(RequestParams):
    profile: str | None = None
    id: str | None = None


class SessionForeignImportResult(IncomingModel):
    session_id: str
    already_imported: bool = False


class SessionForeignListParams(RequestParams):
    profile: str | None = None
    source: Literal["claude", "codex"] | None = None
    offset: int | None = None
    limit: int | None = None


class SessionForeignListResult(IncomingModel):
    sessions: Annotated[list[ForeignSessionRow] | MISSING, Field(title="Sessions")] = (
        MISSING
    )
    next_offset: int | None = None
    host: str
    unreadable: int = 0


class SessionForeignPreviewResult(IncomingModel):
    messages: Annotated[list[ForeignTurn] | MISSING, Field(title="Messages")] = MISSING
    total: int = 0
    truncated: bool = False
    already_imported: str | None = None
    cwd: str | None = None


class SessionHistoryParams(RequestParams):
    session_id: str
    profile: str | None = None


class SessionInterruptParams(RequestParams):
    session_id: str
    profile: str | None = None
    expected_hosted_task_id: str | None = None
    resume: bool | None = None


class SessionInterruptResult(IncomingModel):
    status: Annotated[
        Literal["interrupted", "not_interrupted"], Field(title="InterruptStatus")
    ]
    interrupted: bool | None = None
    turn_isolation: bool | None = None


class SessionListParams(RequestParams):
    profile: str | None = None
    title: str | None = None
    limit: int | None = None
    include_hidden: bool = False


class SessionListRow(IncomingModel):
    id: str
    resolved_id: str | None = None
    title: str = ""
    preview: str = ""
    started_at: float = 0
    message_count: int = 0
    live_message_count: int | None = None
    source: str = ""
    field_lineage_root_id: Annotated[
        str | None, Field(alias="_lineage_root_id", title="Lineage Root Id")
    ] = None


class SessionMostRecentParams(RequestParams):
    profile: str | None = None


class SessionMostRecentResult(IncomingModel):
    session_id: str | None
    title: str | None = None
    started_at: float | None = None
    source: str | None = None


class SessionMutateParams(RequestParams):
    session_id: str
    request_id: str
    expected_revision: int
    operation: str
    payload: dict[str, Any]
    expected_generation: int | None = None


class SessionMutateResult(IncomingModel):
    session_id: str
    operation: str
    revision: int | None = None


class SessionPruneParams(RequestParams):
    filters: Annotated[dict[str, Any] | None, Field(title="Filters")] = None
    never_active_days: float | None = None


class SessionPruneResult(IncomingModel):
    deleted: int
    routing_deleted: int | None = None
    skipped: int | None = None


class SessionReclaimedPayload(IncomingModel):
    session_id: str
    stored_session_id: str
    reason: str


class SessionResumeParams(RequestParams):
    session_id: str
    profile: str | None = None
    cols: int | None = None
    source: str | None = None
    lazy: bool = False
    defer_history: bool = False
    omit_messages: bool = False
    eager_build: bool = False
    close_on_disconnect: bool = False
    inline_images: bool = True


class SessionResumeProgressPayload(IncomingModel):
    phase: str
    status: Annotated[
        Literal["loading", "complete", "failed"], Field(title="ResumePhaseStatus")
    ]
    message_count: int | None = None
    message: str | None = None


class SessionSaveParams(RequestParams):
    session_id: str
    profile: str | None = None


class SessionSaveResult(IncomingModel):
    file: str | None = None


class SessionSetHiddenParams(RequestParams):
    session_id: str
    hidden: bool
    profile: str | None = None


class SessionSetHiddenResult(IncomingModel):
    hidden: bool
    session_key: str


class SessionStats(IncomingModel):
    input_tokens: int
    output_tokens: int
    cache_read_tokens: int
    cache_write_tokens: int
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    reasoning_tokens: int
    api_calls: int
    last_prompt_tokens: int
    context_tokens: int
    context_length: int | None = None
    config_context_length: int | None = None
    context_source: str | None = None
    compression_count: int
    avg_latency_s: float | None = None
    tokens_per_s: float | None = None
    last_turn_tokens: int
    rate_limit: Annotated[dict[str, Any] | None, Field(title="Rate Limit")] = None
    active_subagents: int
    model: str
    provider: str
    fallback_model: str | None = None
    plan_gauge: PlanGauge | None = None


class SessionStatsParams(RequestParams):
    session_id: str


class SessionStatusParams(RequestParams):
    session_id: str
    profile: str | None = None


class SessionStatusResult(IncomingModel):
    output: str


class SessionTitleParams(RequestParams):
    session_id: str
    profile: str | None = None
    title: str | None = None


class SessionTitlePayload(IncomingModel):
    session_id: str
    title: str


class SessionTitleResult(IncomingModel):
    title: str
    session_key: str | None = None
    pending: bool | None = None


class SessionUndoParams(RequestParams):
    session_id: str
    profile: str | None = None
    intent: Literal["retry", "undo"] | None = None


class SessionUsageParams(RequestParams):
    session_id: str
    profile: str | None = None


class SessionUsageResult(IncomingModel):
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
    credits_lines: Annotated[list[str] | None, Field(title="Credits Lines")] = None
    credits_usage_window: bool | None = None
    nous_route: bool | None = None


class SessionWorkspaceMoveParams(RequestParams):
    profile: str | None = None
    session_key: str
    cwd: str


class SessionWorkspaceMoveResult(IncomingModel):
    cwd: str
    branch: str | None = None
    git_repo_root: str | None = None


class StoredTranscriptParams(RequestParams):
    profile: str | None = None
    session_id: str
    subagent_id: str | None = None
    cursor: str | None = None
    limit: int = 100
    order: Literal["oldest", "latest"] = "oldest"
    inline_images: bool = False


class TodoState(IncomingModel):
    todos: Annotated[list[dict[str, Any]], Field(title="Todos")]
    revision: int


class TranscriptMessage(IncomingModel):
    role: str
    text: str | None = None
    content: Any = None
    tool_call_id: str | None = None
    timestamp: float | None = None
    row_id: int | None = None
    display_kind: str | None = None
    display_metadata: Any = None
    name: str | None = None
    context: str | None = None
    args: Annotated[dict[str, Any] | None, Field(title="Args")] = None
    labels: Annotated[list[ToolLabel] | None, Field(title="Labels")] = None
    reasoning: str | None = None


class UndoIntent(RootModel[Literal["retry", "undo"]]):
    root: Annotated[Literal["retry", "undo"], Field(title="UndoIntent")]


class WaitBarrierTarget(IncomingModel):
    type: Literal[WaitBarrierType.SESSION, WaitBarrierType.PID]
    target: str | int
    reason: str = ""


class WaitBarrierUntil(IncomingModel):
    type: Literal[WaitBarrierType.UNTIL]
    until_at: float
    reason: str = ""


class CanonicalCorrectionResult(
    RootModel[CanonicalCorrectionAck | CanonicalVoiceStopped]
):
    root: Annotated[
        CanonicalCorrectionAck | CanonicalVoiceStopped,
        Field(
            description="``session.steer`` / ``session.redirect``: the correction verdict, or ``{voice_stopped: true}``\nwhen the busy-time text was a bare stop phrase that ended the LOCAL voice chat.",
            title="CanonicalCorrectionResult",
        ),
    ]


class CanonicalEventsResult(IncomingModel):
    events: Annotated[list[CanonicalReplayEvent], Field(title="Events")]
    latest_seq: int
    last_sequence: int
    epoch: str
    replay_epoch: str
    truncated: bool
    snapshot_required: bool
    count: int
    open_requests: Annotated[
        list[OpenRequestEntry] | None, Field(title="Open Requests")
    ] = None


class CanonicalListResult(IncomingModel):
    sessions: Annotated[list[CanonicalSessionListRow], Field(title="Sessions")]
    scope: Literal["stored", "live"]
    next_cursor: str | None = None


class CanonicalPendingAdmission(IncomingModel):
    admission_id: str
    ref: CanonicalSessionRef
    sequence: int
    status: Literal["queued", "started", "unknown", "terminal"]
    outcome: str | None
    authority_epoch: int
    execution_generation: int | None
    input_id: str
    text: str
    controls: Annotated[
        list[Literal["steer", "replace"]] | None, Field(title="Controls")
    ] = None
    steering: bool | None = None


class CanonicalSessionHandle(IncomingModel):
    ref: CanonicalSessionRef
    instance_id: str
    authority_epoch: int
    revision: int
    execution_generation: int
    execution_state: Literal["idle", "running", "waiting", "unknown", "terminal"]


class CanonicalSessionInfo(IncomingModel):
    provider: str | None = None
    tools: Annotated[dict[str, list[str]] | None, Field(title="Tools")] = None
    skills: Annotated[dict[str, list[str]] | None, Field(title="Skills")] = None
    mcp_servers: Annotated[list[McpServerStatus] | None, Field(title="Mcp Servers")] = (
        None
    )
    version: str | None = None
    release_date: str | None = None
    update_behind: Any = None
    update_command: str | None = None
    branch: str | None = None
    project: ProjectRef | None = None
    system_prompt: str | None = None
    context_length: int | None = None
    enabled_toolsets: Annotated[list[str] | None, Field(title="Enabled Toolsets")] = (
        None
    )
    tool_availability: Annotated[
        dict[str, Any] | None, Field(title="Tool Availability")
    ] = None
    tool_availability_warnings: Annotated[
        list[str] | None, Field(title="Tool Availability Warnings")
    ] = None
    unknown_toolsets: Annotated[list[str] | None, Field(title="Unknown Toolsets")] = (
        None
    )
    usage: Usage | None = None
    source: str
    model: str | None = None
    lazy: bool
    profile_id: str
    desktop_protocol: str
    profile_name: str
    cwd: str | None = None
    edit_approval_policy: Literal["ask", "workspace_session", "session"] | None = None
    launch_request: Annotated[dict[str, Any] | None, Field(title="Launch Request")] = (
        None
    )
    client: CanonicalClientLabel | None = None
    reasoning_effort: str | None = None
    reasoning_effort_wire: str | None = None
    service_tier: str | None = None
    fast: bool | None = None
    title: str | None = None
    archived: bool | None = None
    started_at: float | None = None
    last_active_at: float | None = None
    yolo: bool | None = None
    api_mode: str | None = None
    tool_count: int | None = None
    credential_hint: str | None = None
    config_warning: str | None = None


class CanonicalSnapshotInfo(IncomingModel):
    provider: str | None = None
    tools: Annotated[dict[str, list[str]] | None, Field(title="Tools")] = None
    skills: Annotated[dict[str, list[str]] | None, Field(title="Skills")] = None
    mcp_servers: Annotated[list[McpServerStatus] | None, Field(title="Mcp Servers")] = (
        None
    )
    version: str | None = None
    release_date: str | None = None
    update_behind: Any = None
    update_command: str | None = None
    branch: str | None = None
    project: ProjectRef | None = None
    system_prompt: str | None = None
    context_length: int | None = None
    enabled_toolsets: Annotated[list[str] | None, Field(title="Enabled Toolsets")] = (
        None
    )
    tool_availability: Annotated[
        dict[str, Any] | None, Field(title="Tool Availability")
    ] = None
    tool_availability_warnings: Annotated[
        list[str] | None, Field(title="Tool Availability Warnings")
    ] = None
    unknown_toolsets: Annotated[list[str] | None, Field(title="Unknown Toolsets")] = (
        None
    )
    usage: Usage | None = None
    desktop_protocol: Literal["hermes-gateway-v1"]
    source: str | None = None
    model: str | None = None
    lazy: bool | None = None
    profile_id: str | None = None
    profile_name: str | None = None
    cwd: str | None = None
    edit_approval_policy: Literal["ask", "workspace_session", "session"] | None = None
    launch_request: Annotated[dict[str, Any] | None, Field(title="Launch Request")] = (
        None
    )
    client: CanonicalClientLabel | None = None
    reasoning_effort: str | None = None
    reasoning_effort_wire: str | None = None
    service_tier: str | None = None
    fast: bool | None = None
    title: str | None = None
    archived: bool | None = None
    started_at: float | None = None
    last_active_at: float | None = None
    yolo: bool | None = None
    api_mode: str | None = None
    tool_count: int | None = None
    credential_hint: str | None = None
    config_warning: str | None = None


class GoalSnapshot(IncomingModel):
    title: str
    status: str
    turns_used: int
    max_turns: int
    contract: GoalContractSnapshot
    subgoals: Annotated[list[str], Field(title="Subgoals")]
    gates: Annotated[list[GoalGateSnapshot], Field(title="Gates")]
    created_at: float | None = None
    updated_at: float | None = None
    paused_reason: str | None = None
    last_verdict: str | None = None
    last_reason: str | None = None
    wait_barrier: Annotated[
        WaitBarrierUntil | WaitBarrierTarget | None, Field(title="Wait Barrier")
    ] = None


class SessionControlSnapshot(IncomingModel):
    goal: GoalSnapshot | None
    loop: LoopSnapshot | None
    heartbeat: HeartbeatSnapshot | None
    revision: str
    updated_at: float


class SessionControlUpdatePayload(IncomingModel):
    control: SessionControlSnapshot


class SessionCwdSetResult(IncomingModel):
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


class SessionHistoryResult(IncomingModel):
    count: int
    messages: Annotated[list[TranscriptMessage], Field(title="Messages")]


class SessionListResult(IncomingModel):
    sessions: Annotated[list[SessionListRow], Field(title="Sessions")]


class SessionResumeResult(IncomingModel):
    session_id: str
    message_count: int
    messages: Annotated[list[TranscriptMessage], Field(title="Messages")]
    info: SessionLiveInfo
    stored_session_id: str | None = None
    resumed: str | None = None
    session_key: str | None = None
    messages_omitted: bool | None = None
    hydrating: bool | None = None
    running: bool | None = None
    turn_started_at: float | None = None
    started_at: float | None = None
    status: str | None = None
    inflight: InflightTurn | None = None
    queued: QueuedPrompt | None = None
    pending_approval: PendingApproval | None = None
    open_requests: Annotated[
        list[OpenRequestEntry] | None, Field(title="Open Requests")
    ] = None
    pending_connection: ConnectionRequestPayload | None = None
    todo_state: TodoState | None = None
    auto_continue: AutoContinue | None = None


class SessionUndoResult(IncomingModel):
    removed: int
    undo_hint: UndoRollbackHint | None = None


class SessionUsagePayload(IncomingModel):
    usage: Usage | None = None
    input_tokens: int | None = None
    output_tokens: int | None = None
    cache_read_tokens: int | None = None
    cache_write_tokens: int | None = None
    prompt_tokens: int | None = None
    completion_tokens: int | None = None
    total_tokens: int | None = None
    reasoning_tokens: int | None = None
    api_calls: int | None = None
    last_prompt_tokens: int | None = None
    context_tokens: int | None = None
    context_length: int | None = None
    config_context_length: int | None = None
    context_source: str | None = None
    compression_count: int | None = None
    avg_latency_s: float | None = None
    tokens_per_s: float | None = None
    last_turn_tokens: int | None = None
    rate_limit: Annotated[dict[str, Any] | None, Field(title="Rate Limit")] = None
    active_subagents: int | None = None
    model: str | None = None
    provider: str | None = None
    fallback_model: str | None = None
    plan_gauge: PlanGauge | None = None


class StoredTranscriptRow(IncomingModel):
    role: str
    text: str | None = None
    content: Any = None
    tool_call_id: str | None = None
    timestamp: float | None = None
    row_id: int | None = None
    display_kind: str | None = None
    display_metadata: Any = None
    name: str | None = None
    context: str | None = None
    args: Annotated[dict[str, Any] | None, Field(title="Args")] = None
    labels: Annotated[list[ToolLabel] | None, Field(title="Labels")] = None
    reasoning: str | None = None
    row_kind: Literal["message", "compaction"]
    compacted_messages: int | None = None
    truncated: bool | None = None


class CanonicalSnapshot(IncomingModel):
    session_id: str
    stored_session_id: str
    messages: Annotated[list[TranscriptMessage], Field(title="Messages")]
    messages_omitted: bool | None = None
    display_messages: Annotated[
        list[TranscriptMessage] | None, Field(title="Display Messages")
    ] = None
    message_count: int
    running: bool
    authority_epoch: int
    replay_epoch: str
    last_sequence: int
    subscription_id: str
    revision: int
    execution_generation: int
    pending: Annotated[list[CanonicalPendingAdmission], Field(title="Pending")]
    prompts: Annotated[list[CanonicalPendingPrompt], Field(title="Prompts")]
    info: CanonicalSnapshotInfo
    pending_connection: ConnectionRequestPayload | None = None
    todo_state: TodoState | None = None
    open_requests: Annotated[
        list[OpenRequestEntry] | None, Field(title="Open Requests")
    ] = None


class SessionActivateResult(IncomingModel):
    session_id: str
    message_count: int
    messages: Annotated[list[TranscriptMessage], Field(title="Messages")]
    info: SessionLiveInfo
    stored_session_id: str | None = None
    resumed: str | None = None
    session_key: str | None = None
    messages_omitted: bool | None = None
    hydrating: bool | None = None
    running: bool | None = None
    turn_started_at: float | None = None
    started_at: float | None = None
    status: str | None = None
    inflight: InflightTurn | None = None
    queued: QueuedPrompt | None = None
    pending_approval: PendingApproval | None = None
    open_requests: Annotated[
        list[OpenRequestEntry] | None, Field(title="Open Requests")
    ] = None
    pending_connection: ConnectionRequestPayload | None = None
    todo_state: TodoState | None = None
    auto_continue: AutoContinue | None = None


class SessionBranchResult(IncomingModel):
    session_id: str
    stored_session_id: str
    title: str
    parent: str
    message_count: int
    messages: Annotated[list[TranscriptMessage], Field(title="Messages")]
    info: SessionLiveInfo


class SessionBranchStoredResult(IncomingModel):
    session_id: str
    stored_session_id: str
    message_count: int
    messages_omitted: bool
    info: SessionLiveInfo


class SessionBranchWholeResult(IncomingModel):
    session_id: str
    stored_session_id: str
    title: str
    parent: str
    message_count: int
    messages_omitted: bool
    info: SessionLiveInfo


class SessionCompressResult(IncomingModel):
    status: str | None = None
    removed: int | None = None
    before_messages: int | None = None
    after_messages: int | None = None
    before_tokens: int | None = None
    after_tokens: int | None = None
    summary: CompressionSummary | None = None
    usage: Usage | None = None
    info: SessionLiveInfo | None = None
    messages: Annotated[list[TranscriptMessage] | None, Field(title="Messages")] = None
    compressed: bool | None = None
    lock_held: bool | None = None
    message: str | None = None
    turn_isolation: bool | None = None
    host_ack: Annotated[dict[str, Any] | None, Field(title="Host Ack")] = None


class SessionControlReadResult(IncomingModel):
    control: SessionControlSnapshot


class SessionControlResult(IncomingModel):
    control: SessionControlSnapshot
    dispatch: SessionControlDispatch


class SessionCreateResult(IncomingModel):
    session_id: str
    stored_session_id: str
    message_count: int
    messages: Annotated[list[TranscriptMessage], Field(title="Messages")]
    info: SessionLiveInfo


class StoredTranscriptResult(IncomingModel):
    session_id: str
    rows: Annotated[list[StoredTranscriptRow], Field(title="Rows")]
    next_cursor: str | None
    reset: bool
    subagent_id: str | None = None
    available: bool | None = None
    running: bool | None = None
    child_session_id: str | None = None
