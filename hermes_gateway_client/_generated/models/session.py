# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from ._missing import MISSING
from .shared import (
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


class AutoContinue(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    attempt: Annotated[int, Field(title="Attempt")]
    interrupted_at: Annotated[float, Field(title="Interrupted At")]


class CanonicalClientLabel(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    version: Annotated[str | None, Field(title="Version")] = None
    kind: Annotated[str | None, Field(title="Kind")] = None


class CanonicalControlParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    session_id: Annotated[str, Field(title="Session Id")]
    execution_generation: Annotated[int, Field(title="Execution Generation")]


class CanonicalCorrectionAck(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    status: Annotated[
        Literal["queued", "redirected", "rejected"], Field(title="Status")
    ]
    text: Annotated[str, Field(title="Text")]
    execution_generation: Annotated[int, Field(title="Execution Generation")]
    authority_epoch: Annotated[int, Field(title="Authority Epoch")]
    delivered: Annotated[Literal[False] | None, Field(title="Delivered")] = None


class CanonicalCorrectionParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    session_id: Annotated[str, Field(title="Session Id")]
    execution_generation: Annotated[int, Field(title="Execution Generation")]
    text: Annotated[str, Field(title="Text")]


class CanonicalCreateParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    request_id: Annotated[str | None, Field(title="Request Id")] = None
    source: Annotated[
        Literal["cli", "tui", "gui", "acp", "tool", "oneshot"], Field(title="Source")
    ] = "cli"
    cwd: Annotated[str | None, Field(title="Cwd")] = None
    row_cwd: Annotated[str | None, Field(title="Row Cwd")] = None
    model: Annotated[str | None, Field(title="Model")] = None
    provider: Annotated[str | None, Field(title="Provider")] = None
    base_url: Annotated[str | None, Field(title="Base Url")] = None
    api_key: Annotated[str | None, Field(title="Api Key")] = None
    toolsets: Annotated[list[str] | None, Field(title="Toolsets")] = None
    reasoning: Annotated[str | None, Field(title="Reasoning")] = None
    max_turns: Annotated[int | str | None, Field(title="Max Turns")] = None
    ignore_rules: Annotated[bool, Field(title="Ignore Rules")] = False
    yolo: Annotated[bool, Field(title="Yolo")] = False
    safe_mode: Annotated[bool, Field(title="Safe Mode")] = False
    ignore_user_config: Annotated[bool, Field(title="Ignore User Config")] = False
    skills: Annotated[list[str] | None, Field(title="Skills")] = None
    checkpoints: Annotated[bool, Field(title="Checkpoints")] = False
    accept_hooks: Annotated[bool, Field(title="Accept Hooks")] = False
    pass_session_id: Annotated[bool, Field(title="Pass Session Id")] = False
    editor: Annotated[dict[str, Any] | None, Field(title="Editor")] = None
    title: Annotated[str | None, Field(title="Title")] = None
    hidden: Annotated[bool, Field(title="Hidden")] = False
    follow_profile_config: Annotated[
        bool | None, Field(title="Follow Profile Config")
    ] = None
    service_tier: Annotated[str | None, Field(title="Service Tier")] = None
    cwd_explicit: Annotated[bool | None, Field(title="Cwd Explicit")] = None
    run_budget: Annotated[float | None, Field(title="Run Budget")] = None
    verbose: Annotated[bool, Field(title="Verbose")] = False
    client_env: Annotated[dict[str, str] | None, Field(title="Client Env")] = None
    client: CanonicalClientIdentity | None = None


class CanonicalEventsParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    session_id: Annotated[str, Field(title="Session Id")]
    last_sequence: Annotated[int, Field(title="Last Sequence")] = 0
    last_seen: Annotated[int, Field(title="Last Seen")] = 0
    replay_epoch: Annotated[str | None, Field(title="Replay Epoch")] = None


class CanonicalListParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    scope: Annotated[Literal["live", "stored"], Field(title="Scope")] = "live"
    limit: Annotated[int, Field(title="Limit")] = 200
    title: Annotated[str | None, Field(title="Title")] = None
    include_hidden: Annotated[bool, Field(title="Include Hidden")] = False
    workspace: Annotated[str | None, Field(title="Workspace")] = None
    picker: Annotated[bool, Field(title="Picker")] = False
    query: Annotated[str | None, Field(title="Query")] = None
    cursor: Annotated[str | None, Field(title="Cursor")] = None


class CanonicalPendingPrompt(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    kind: Annotated[Literal["approval", "clarify"], Field(title="Kind")]
    prompt_id: Annotated[str, Field(title="Prompt Id")]
    execution_generation: Annotated[int, Field(title="Execution Generation")]
    choices: Annotated[list[str], Field(title="Choices")]
    command: Annotated[str | None, Field(title="Command")] = None
    description: Annotated[str | None, Field(title="Description")] = None
    edit: Annotated[dict[str, Any] | None, Field(title="Edit")] = None
    question: Annotated[str | None, Field(title="Question")] = None
    multi_select: Annotated[bool | None, Field(title="Multi Select")] = None
    timeout_s: Annotated[int | None, Field(title="Timeout S")] = None


class CanonicalReplayEvent(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    type: Annotated[str, Field(title="Type")]
    session_id: Annotated[str, Field(title="Session Id")]
    payload: Annotated[dict[str, Any], Field(title="Payload")]
    replay_epoch: Annotated[str, Field(title="Replay Epoch")]
    seq: Annotated[int, Field(title="Seq")]
    authority_epoch: Annotated[int | None, Field(title="Authority Epoch")] = None
    execution_generation: Annotated[int | None, Field(title="Execution Generation")] = (
        None
    )
    admission_id: Annotated[str | None, Field(title="Admission Id")] = None


class CanonicalResumeParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    session_id: Annotated[str, Field(title="Session Id")] = ""
    title: Annotated[str | None, Field(title="Title")] = None
    latest: Annotated[Literal["cli", "tui"] | None, Field(title="Latest")] = None
    workspace: Annotated[str | None, Field(title="Workspace")] = None
    source: Annotated[str | None, Field(title="Source")] = None
    editor: Annotated[dict[str, Any] | None, Field(title="Editor")] = None
    api_key: Annotated[str | None, Field(title="Api Key")] = None
    defer_history: Annotated[bool, Field(title="Defer History")] = False
    omit_messages: Annotated[bool, Field(title="Omit Messages")] = False
    cols: Annotated[int | None, Field(title="Cols")] = None
    display_projection: Annotated[bool, Field(title="Display Projection")] = False


class CanonicalSessionInfoParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]


class CanonicalSessionListRow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    id: Annotated[str, Field(title="Id")]
    title: Annotated[str, Field(title="Title")]
    source: Annotated[str | None, Field(title="Source")]
    started_at: Annotated[float | None, Field(title="Started At")]
    message_count: Annotated[int, Field(title="Message Count")]
    running: Annotated[bool, Field(title="Running")]
    model: Annotated[str | None, Field(title="Model")] = None
    resolved_id: Annotated[str | None, Field(title="Resolved Id")] = None
    root_title: Annotated[str | None, Field(title="Root Title")] = None
    preview: Annotated[str | None, Field(title="Preview")] = None
    last_reply: Annotated[str | None, Field(title="Last Reply")] = None
    cwd: Annotated[str | None, Field(title="Cwd")] = None
    git_branch: Annotated[str | None, Field(title="Git Branch")] = None
    workspace: Annotated[str | None, Field(title="Workspace")] = None
    last_active_at: Annotated[float | None, Field(title="Last Active At")] = None
    pinned: Annotated[bool | None, Field(title="Pinned")] = None


class CompressionSummary(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    noop: Annotated[bool, Field(title="Noop")] = False
    aborted: Annotated[bool, Field(title="Aborted")] = False
    refused_would_grow: Annotated[bool | None, Field(title="Refused Would Grow")] = None
    fallback_used: Annotated[bool | None, Field(title="Fallback Used")] = None
    headline: Annotated[str, Field(title="Headline")] = ""
    token_line: Annotated[str, Field(title="Token Line")] = ""
    note: Annotated[str | None, Field(title="Note")] = None


class ContextCategory(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    color: Annotated[str, Field(title="Color")]
    id: Annotated[str, Field(title="Id")]
    label: Annotated[str, Field(title="Label")]
    tokens: Annotated[int, Field(title="Tokens")]


class ContextFileSource(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    label: Annotated[str, Field(title="Label")]
    path: Annotated[str, Field(title="Path")]
    chars: Annotated[int, Field(title="Chars")]
    est_tokens: Annotated[int, Field(title="Est Tokens")]
    loaded: Annotated[bool, Field(title="Loaded")]
    status: Annotated[str, Field(title="Status")]


class CorrectionStatus(RootModel[Literal["queued", "redirected", "rejected"]]):
    root: Annotated[
        Literal["queued", "redirected", "rejected"], Field(title="CorrectionStatus")
    ]


class ForeignSessionRow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    source: Annotated[Literal["claude", "codex"], Field(title="ForeignSource")]
    label: Annotated[str, Field(title="Label")]
    title: Annotated[str, Field(title="Title")] = ""
    cwd: Annotated[str | None, Field(title="Cwd")] = None
    mtime: Annotated[float, Field(title="Mtime")]
    turn_count: Annotated[int, Field(title="Turn Count")] = 0
    excerpt: Annotated[str, Field(title="Excerpt")] = ""


class ForeignSource(RootModel[Literal["claude", "codex"]]):
    root: Annotated[Literal["claude", "codex"], Field(title="ForeignSource")]


class ForeignTurn(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    role: Annotated[str, Field(title="Role")]
    content: Annotated[str, Field(title="Content")]


class GoalContractSnapshot(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    outcome: Annotated[str, Field(title="Outcome")] = ""
    verification: Annotated[str, Field(title="Verification")] = ""
    constraints: Annotated[str, Field(title="Constraints")] = ""
    boundaries: Annotated[str, Field(title="Boundaries")] = ""
    stop_when: Annotated[str, Field(title="Stop When")] = ""


class GoalGateSnapshot(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    command: Annotated[str, Field(title="Command")]
    timeout_seconds: Annotated[int, Field(title="Timeout Seconds")]
    max_retries: Annotated[int, Field(title="Max Retries")]
    attempts: Annotated[int, Field(title="Attempts")]
    last_exit_code: Annotated[int | None, Field(title="Last Exit Code")] = None


class HeartbeatSnapshot(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    prompt: Annotated[str, Field(title="Prompt")]
    status: Annotated[str, Field(title="Status")]
    interval_seconds: Annotated[int, Field(title="Interval Seconds")]
    created_at: Annotated[float, Field(title="Created At")]
    last_fired_at: Annotated[float, Field(title="Last Fired At")]
    fire_count: Annotated[int, Field(title="Fire Count")]


class InflightTurn(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    assistant: Annotated[str, Field(title="Assistant")] = ""
    streaming: Annotated[bool, Field(title="Streaming")] = False
    user: Annotated[str, Field(title="User")] = ""
    display_kind: Annotated[str | None, Field(title="Display Kind")] = None
    display_metadata: Annotated[
        dict[str, Any] | None, Field(title="Display Metadata")
    ] = None
    corrections: Annotated[list[str] | None, Field(title="Corrections")] = None
    correction_offsets: Annotated[
        list[int] | None, Field(title="Correction Offsets")
    ] = None
    error: Annotated[str | None, Field(title="Error")] = None
    status: Annotated[str | None, Field(title="Status")] = None
    recoverable: Annotated[bool | None, Field(title="Recoverable")] = None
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


class LoopSnapshot(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    prompt: Annotated[str, Field(title="Prompt")]
    status: Annotated[str, Field(title="Status")]
    mode: Annotated[str, Field(title="Mode")]
    interval_seconds: Annotated[float, Field(title="Interval Seconds")]
    current_delay: Annotated[float, Field(title="Current Delay")]
    times: Annotated[int, Field(title="Times")]
    until: Annotated[str, Field(title="Until")]
    max_ticks: Annotated[int, Field(title="Max Ticks")]
    ticks_fired: Annotated[int, Field(title="Ticks Fired")]
    created_at: Annotated[float, Field(title="Created At")]
    last_fired_at: Annotated[float, Field(title="Last Fired At")]
    next_due_at: Annotated[float, Field(title="Next Due At")]
    awaiting_response: Annotated[bool, Field(title="Awaiting Response")]
    deferred_by_goal: Annotated[bool, Field(title="Deferred By Goal")]
    paused_reason: Annotated[str | None, Field(title="Paused Reason")] = None
    last_stop_reason: Annotated[str | None, Field(title="Last Stop Reason")] = None


class NousUsageBar(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    kind: Annotated[Literal["plan", "topup"], Field(title="Kind")]
    remaining_usd: Annotated[float, Field(title="Remaining Usd")]
    total_usd: Annotated[float, Field(title="Total Usd")]
    spent_usd: Annotated[float, Field(title="Spent Usd")] = 0.0


class NousUsageDollars(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    available: Annotated[bool, Field(title="Available")]
    status: Annotated[str, Field(title="Status")] = "free"
    plan_name: Annotated[str | None, Field(title="Plan Name")] = None
    renews_at: Annotated[str | None, Field(title="Renews At")] = None
    renews_display: Annotated[str | None, Field(title="Renews Display")] = None
    subscription_remaining_usd: Annotated[
        float | None, Field(title="Subscription Remaining Usd")
    ] = None
    topup_remaining_usd: Annotated[float | None, Field(title="Topup Remaining Usd")] = (
        None
    )
    total_spendable_usd: Annotated[float | None, Field(title="Total Spendable Usd")] = (
        None
    )
    plan_bar: NousUsageBar | None = None
    topup_bar: NousUsageBar | None = None


class OpenRequestEntry(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    method: Annotated[str, Field(title="Method")]
    params: Annotated[dict[str, Any], Field(title="Params")]


class PromptCacheWindow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    guaranteed_until: Annotated[float | None, Field(title="Guaranteed Until")]
    estimated_until: Annotated[float | None, Field(title="Estimated Until")]
    tier: Annotated[str | None, Field(title="Tier")]
    confidence: Annotated[str, Field(title="Confidence")]
    reason: Annotated[str, Field(title="Reason")]
    refreshed_at: Annotated[float | None, Field(title="Refreshed At")] = None
    coverage: Annotated[dict[str, float], Field(title="Coverage")] = {}
    warming_off: Annotated[bool, Field(title="Warming Off")] = False
    tier_pending: Annotated[bool, Field(title="Tier Pending")] = False
    learned: Annotated[str | None, Field(title="Learned")] = None


class QueuedPrompt(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    user: Annotated[str, Field(title="User")]


class ResumePhaseStatus(RootModel[Literal["loading", "complete", "failed"]]):
    root: Annotated[
        Literal["loading", "complete", "failed"], Field(title="ResumePhaseStatus")
    ]


class SeedMessage(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    role: Annotated[str, Field(title="Role")]
    content: Annotated[str | None, Field(title="Content")] = None
    text: Annotated[str | None, Field(title="Text")] = None
    display_kind: Annotated[str | None, Field(title="Display Kind")] = None


class SessionAccountUsage(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    lines: Annotated[list[str], Field(title="Lines")]
    nous_lines: Annotated[list[str], Field(title="Nous Lines")] = []
    nous_route: Annotated[bool, Field(title="Nous Route")]
    nous_usage: NousUsageDollars | None = None


class SessionAccountUsageParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]


class SessionActivateParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    cols: Annotated[int | None, Field(title="Cols")] = None
    omit_messages: Annotated[bool, Field(title="Omit Messages")] = False


class SessionActiveItem(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    current: Annotated[bool, Field(title="Current")]
    id: Annotated[str, Field(title="Id")]
    last_active: Annotated[float, Field(title="Last Active")]
    message_count: Annotated[int, Field(title="Message Count")]
    model: Annotated[str, Field(title="Model")]
    preview: Annotated[str, Field(title="Preview")]
    session_key: Annotated[str, Field(title="Session Key")]
    source: Annotated[str | None, Field(title="Source")] = None
    started_at: Annotated[float, Field(title="Started At")]
    status: Annotated[
        Literal["idle", "starting", "waiting", "working", "streaming", "resuming"],
        Field(title="LiveSessionStatus"),
    ]
    title: Annotated[str, Field(title="Title")]


class SessionActiveListParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    current_session_id: Annotated[str | None, Field(title="Current Session Id")] = None


class SessionActiveListResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    sessions: Annotated[list[SessionActiveItem], Field(title="Sessions")]


class SessionArchiveParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    session_key: Annotated[str | None, Field(title="Session Key")] = None
    archived: Annotated[bool, Field(title="Archived")] = True
    profile: Annotated[str | None, Field(title="Profile")] = None


class SessionArchiveResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    archived: Annotated[bool, Field(title="Archived")]
    session_key: Annotated[str, Field(title="Session Key")]


class SessionAutomationParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    kind: Annotated[Literal["goal", "loop", "heartbeat"], Field(title="Kind")]
    call: Annotated[str, Field(title="Call")]
    args: Annotated[list[Any] | None, Field(title="Args")] = None
    kwargs: Annotated[dict[str, Any] | None, Field(title="Kwargs")] = None


class SessionAutomationResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    state: Annotated[str | None, Field(title="State")]
    value: Annotated[Any, Field(title="Value")] = None
    error: Annotated[dict[str, str] | None, Field(title="Error")] = None


class SessionBranchParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str | None, Field(title="Name")] = None
    count: Annotated[int | None, Field(title="Count")] = None
    idempotency_key: Annotated[str | None, Field(title="Idempotency Key")] = None


class SessionBranchStoredParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    parent_session_id: Annotated[str, Field(min_length=1, title="Parent Session Id")]
    cols: Annotated[int | None, Field(title="Cols")] = None
    source: Annotated[str | None, Field(title="Source")] = None
    cwd: Annotated[str | None, Field(title="Cwd")] = None
    idempotency_key: Annotated[str | None, Field(title="Idempotency Key")] = None


class SessionBranchWholeParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str | None, Field(title="Name")] = None
    idempotency_key: Annotated[str | None, Field(title="Idempotency Key")] = None


class SessionCloseParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class SessionCloseResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    closed: Annotated[bool, Field(title="Closed")]
    messages: Annotated[list[str] | MISSING, Field(title="Messages")] = MISSING


class SessionCompressParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    focus_topic: Annotated[str | None, Field(title="Focus Topic")] = None


class SessionContextBreakdownParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class SessionContextBreakdownResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    categories: Annotated[list[ContextCategory], Field(title="Categories")]
    context_max: Annotated[int, Field(title="Context Max")]
    context_percent: Annotated[int, Field(title="Context Percent")]
    context_used: Annotated[int, Field(title="Context Used")]
    estimated_total: Annotated[int, Field(title="Estimated Total")]
    context_estimated: Annotated[bool, Field(title="Context Estimated")]
    context_source: Annotated[str, Field(title="Context Source")]
    model: Annotated[str, Field(title="Model")]
    context_files: Annotated[
        list[ContextFileSource], Field(title="Context Files", validate_default=True)
    ] = []
    prompt_cache: PromptCacheWindow | None = None


class SessionControlArgs(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    text: Annotated[str | None, Field(title="Text")] = None
    index: Annotated[int | None, Field(title="Index")] = None


class SessionControlDispatch(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    type: Annotated[str | None, Field(title="Type")]
    output: Annotated[str | None, Field(title="Output")]
    notice: Annotated[str | None, Field(title="Notice")]
    message: Annotated[str | None, Field(title="Message")]
    display: Annotated[str | None, Field(title="Display")]


class SessionControlParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    session_id: Annotated[str, Field(title="Session Id")]
    action: Annotated[str, Field(title="Action")]
    args: SessionControlArgs | None = None


class SessionControlReadParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    session_id: Annotated[str, Field(title="Session Id")]


class SessionCorrectionParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    text: Annotated[str, Field(title="Text")]


class SessionCorrectionResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    status: Annotated[
        Literal["queued", "redirected", "rejected"], Field(title="CorrectionStatus")
    ]
    text: Annotated[str, Field(title="Text")]


class SessionCreateParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    cols: Annotated[int | None, Field(title="Cols")] = None
    source: Annotated[str | None, Field(title="Source")] = None
    cwd: Annotated[str | None, Field(title="Cwd")] = None
    cwd_explicit: Annotated[bool | None, Field(title="Cwd Explicit")] = None
    messages: Annotated[list[SeedMessage] | None, Field(title="Messages")] = None
    parent_session_id: Annotated[str | None, Field(title="Parent Session Id")] = None
    title: Annotated[str | None, Field(title="Title")] = None
    model: Annotated[str | None, Field(title="Model")] = None
    provider: Annotated[str | None, Field(title="Provider")] = None
    reasoning_effort: Annotated[str | None, Field(title="Reasoning Effort")] = None
    fast: Annotated[bool | None, Field(title="Fast")] = None
    service_tier: Annotated[str | None, Field(title="Service Tier")] = None
    close_on_disconnect: Annotated[bool, Field(title="Close On Disconnect")] = False
    hidden: Annotated[bool, Field(title="Hidden")] = False
    room_plumbing: Annotated[bool, Field(title="Room Plumbing")] = False
    follow_profile_config: Annotated[bool, Field(title="Follow Profile Config")] = False
    idempotency_key: Annotated[str | None, Field(title="Idempotency Key")] = None


class SessionCwdSetParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    cwd: Annotated[str, Field(title="Cwd")]


class SessionDeleteParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class SessionDeleteResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    deleted: Annotated[str, Field(title="Deleted")]


class SessionDetachParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    subscription_id: Annotated[str, Field(title="Subscription Id")]
    end_reason: Annotated[str | None, Field(title="End Reason")] = None


class SessionDetachResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    subscription_id: Annotated[str, Field(title="Subscription Id")]
    detached: Annotated[bool, Field(title="Detached")]


class SessionEventsSinceParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    last_seen: Annotated[int | None, Field(title="Last Seen")] = None
    replay_epoch: Annotated[str | None, Field(title="Replay Epoch")] = None


class SessionEventsSinceResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    events: Annotated[list[dict[str, Any]], Field(title="Events")]
    latest_seq: Annotated[int, Field(title="Latest Seq")]
    truncated: Annotated[bool, Field(title="Truncated")]
    count: Annotated[int, Field(title="Count")]
    epoch: Annotated[str, Field(title="Epoch")]
    open_requests: Annotated[list[OpenRequestEntry], Field(title="Open Requests")]


class SessionEventsStatsParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None


class SessionEventsStatsResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    sessions: Annotated[int, Field(title="Sessions")]
    events: Annotated[int, Field(title="Events")]
    bytes: Annotated[int, Field(title="Bytes")]
    max_per_session: Annotated[int, Field(title="Max Per Session")]
    max_bytes_per_session: Annotated[int, Field(title="Max Bytes Per Session")]
    max_bytes_process: Annotated[int, Field(title="Max Bytes Process")]


class SessionExportParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    format: Annotated[str, Field(title="Format")] = "json"
    redact: Annotated[bool, Field(title="Redact")] = False


class SessionExportResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    format: Annotated[str, Field(title="Format")]
    filename: Annotated[str, Field(title="Filename")]
    content: Annotated[str, Field(title="Content")]


class SessionForeignIdParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    id: Annotated[str | None, Field(title="Id")] = None


class SessionForeignImportResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    already_imported: Annotated[bool, Field(title="Already Imported")] = False


class SessionForeignListParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    source: Literal["claude", "codex"] | None = None
    offset: Annotated[int | None, Field(title="Offset")] = None
    limit: Annotated[int | None, Field(title="Limit")] = None


class SessionForeignListResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    sessions: Annotated[list[ForeignSessionRow] | MISSING, Field(title="Sessions")] = (
        MISSING
    )
    next_offset: Annotated[int | None, Field(title="Next Offset")] = None
    host: Annotated[str, Field(title="Host")]
    unreadable: Annotated[int, Field(title="Unreadable")] = 0


class SessionForeignPreviewResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    messages: Annotated[list[ForeignTurn] | MISSING, Field(title="Messages")] = MISSING
    total: Annotated[int, Field(title="Total")] = 0
    truncated: Annotated[bool, Field(title="Truncated")] = False
    already_imported: Annotated[str | None, Field(title="Already Imported")] = None
    cwd: Annotated[str | None, Field(title="Cwd")] = None


class SessionHistoryParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class SessionInterruptParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    expected_hosted_task_id: Annotated[
        str | None, Field(title="Expected Hosted Task Id")
    ] = None
    resume: Annotated[bool | None, Field(title="Resume")] = None


class SessionInterruptResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    status: Annotated[
        Literal["interrupted", "not_interrupted"], Field(title="InterruptStatus")
    ]
    interrupted: Annotated[bool | None, Field(title="Interrupted")] = None
    turn_isolation: Annotated[bool | None, Field(title="Turn Isolation")] = None


class SessionListParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    title: Annotated[str | None, Field(title="Title")] = None
    limit: Annotated[int | None, Field(title="Limit")] = None
    include_hidden: Annotated[bool, Field(title="Include Hidden")] = False


class SessionListRow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    resolved_id: Annotated[str | None, Field(title="Resolved Id")] = None
    title: Annotated[str, Field(title="Title")] = ""
    preview: Annotated[str, Field(title="Preview")] = ""
    started_at: Annotated[float, Field(title="Started At")] = 0
    message_count: Annotated[int, Field(title="Message Count")] = 0
    live_message_count: Annotated[int | None, Field(title="Live Message Count")] = None
    source: Annotated[str, Field(title="Source")] = ""
    field_lineage_root_id: Annotated[
        str | None, Field(alias="_lineage_root_id", title="Lineage Root Id")
    ] = None


class SessionMostRecentParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None


class SessionMostRecentResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str | None, Field(title="Session Id")]
    title: Annotated[str | None, Field(title="Title")] = None
    started_at: Annotated[float | None, Field(title="Started At")] = None
    source: Annotated[str | None, Field(title="Source")] = None


class SessionMutateParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    request_id: Annotated[str, Field(title="Request Id")]
    expected_revision: Annotated[int, Field(title="Expected Revision")]
    operation: Annotated[str, Field(title="Operation")]
    payload: Annotated[dict[str, Any], Field(title="Payload")]
    expected_generation: Annotated[int | None, Field(title="Expected Generation")] = (
        None
    )


class SessionMutateResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    operation: Annotated[str, Field(title="Operation")]
    revision: Annotated[int | None, Field(title="Revision")] = None


class SessionPruneParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    filters: Annotated[dict[str, Any] | None, Field(title="Filters")] = None
    never_active_days: Annotated[float | None, Field(title="Never Active Days")] = None


class SessionPruneResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    deleted: Annotated[int, Field(title="Deleted")]
    routing_deleted: Annotated[int | None, Field(title="Routing Deleted")] = None
    skipped: Annotated[int | None, Field(title="Skipped")] = None


class SessionReclaimedPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    stored_session_id: Annotated[str, Field(title="Stored Session Id")]
    reason: Annotated[str, Field(title="Reason")]


class SessionResumeParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    cols: Annotated[int | None, Field(title="Cols")] = None
    source: Annotated[str | None, Field(title="Source")] = None
    lazy: Annotated[bool, Field(title="Lazy")] = False
    defer_history: Annotated[bool, Field(title="Defer History")] = False
    omit_messages: Annotated[bool, Field(title="Omit Messages")] = False
    eager_build: Annotated[bool, Field(title="Eager Build")] = False
    close_on_disconnect: Annotated[bool, Field(title="Close On Disconnect")] = False
    inline_images: Annotated[bool, Field(title="Inline Images")] = True


class SessionResumeProgressPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    phase: Annotated[str, Field(title="Phase")]
    status: Annotated[
        Literal["loading", "complete", "failed"], Field(title="ResumePhaseStatus")
    ]
    message_count: Annotated[int | None, Field(title="Message Count")] = None
    message: Annotated[str | None, Field(title="Message")] = None


class SessionSaveParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class SessionSaveResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    file: Annotated[str | None, Field(title="File")] = None


class SessionSetHiddenParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    hidden: Annotated[bool, Field(title="Hidden")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class SessionSetHiddenResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    hidden: Annotated[bool, Field(title="Hidden")]
    session_key: Annotated[str, Field(title="Session Key")]


class SessionStats(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    input_tokens: Annotated[int, Field(title="Input Tokens")]
    output_tokens: Annotated[int, Field(title="Output Tokens")]
    cache_read_tokens: Annotated[int, Field(title="Cache Read Tokens")]
    cache_write_tokens: Annotated[int, Field(title="Cache Write Tokens")]
    prompt_tokens: Annotated[int, Field(title="Prompt Tokens")]
    completion_tokens: Annotated[int, Field(title="Completion Tokens")]
    total_tokens: Annotated[int, Field(title="Total Tokens")]
    reasoning_tokens: Annotated[int, Field(title="Reasoning Tokens")]
    api_calls: Annotated[int, Field(title="Api Calls")]
    last_prompt_tokens: Annotated[int, Field(title="Last Prompt Tokens")]
    context_tokens: Annotated[int, Field(title="Context Tokens")]
    context_length: Annotated[int | None, Field(title="Context Length")] = None
    config_context_length: Annotated[
        int | None, Field(title="Config Context Length")
    ] = None
    context_source: Annotated[str | None, Field(title="Context Source")] = None
    compression_count: Annotated[int, Field(title="Compression Count")]
    avg_latency_s: Annotated[float | None, Field(title="Avg Latency S")] = None
    tokens_per_s: Annotated[float | None, Field(title="Tokens Per S")] = None
    last_turn_tokens: Annotated[int, Field(title="Last Turn Tokens")]
    rate_limit: Annotated[dict[str, Any] | None, Field(title="Rate Limit")] = None
    active_subagents: Annotated[int, Field(title="Active Subagents")]
    model: Annotated[str, Field(title="Model")]
    provider: Annotated[str, Field(title="Provider")]
    fallback_model: Annotated[str | None, Field(title="Fallback Model")] = None
    plan_gauge: PlanGauge | None = None


class SessionStatsParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]


class SessionStatusParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class SessionStatusResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    output: Annotated[str, Field(title="Output")]


class SessionTitleParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    title: Annotated[str | None, Field(title="Title")] = None


class SessionTitlePayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    title: Annotated[str, Field(title="Title")]


class SessionTitleResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    title: Annotated[str, Field(title="Title")]
    session_key: Annotated[str | None, Field(title="Session Key")] = None
    pending: Annotated[bool | None, Field(title="Pending")] = None


class SessionUndoParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    intent: Literal["retry", "undo"] | None = None


class SessionUsageParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class SessionUsageResult(BaseModel):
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
    credits_lines: Annotated[list[str] | None, Field(title="Credits Lines")] = None
    credits_usage_window: Annotated[
        bool | None, Field(title="Credits Usage Window")
    ] = None
    nous_route: Annotated[bool | None, Field(title="Nous Route")] = None


class SessionWorkspaceMoveParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    session_key: Annotated[str, Field(title="Session Key")]
    cwd: Annotated[str, Field(title="Cwd")]


class SessionWorkspaceMoveResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    cwd: Annotated[str, Field(title="Cwd")]
    branch: Annotated[str | None, Field(title="Branch")] = None
    git_repo_root: Annotated[str | None, Field(title="Git Repo Root")] = None


class StoredTranscriptParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    session_id: Annotated[str, Field(title="Session Id")]
    subagent_id: Annotated[str | None, Field(title="Subagent Id")] = None
    cursor: Annotated[str | None, Field(title="Cursor")] = None
    limit: Annotated[int, Field(title="Limit")] = 100
    order: Annotated[Literal["oldest", "latest"], Field(title="Order")] = "oldest"
    inline_images: Annotated[bool, Field(title="Inline Images")] = False


class TodoState(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    todos: Annotated[list[dict[str, Any]], Field(title="Todos")]
    revision: Annotated[int, Field(title="Revision")]


class TranscriptMessage(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    role: Annotated[str, Field(title="Role")]
    text: Annotated[str | None, Field(title="Text")] = None
    content: Annotated[Any, Field(title="Content")] = None
    tool_call_id: Annotated[str | None, Field(title="Tool Call Id")] = None
    timestamp: Annotated[float | None, Field(title="Timestamp")] = None
    row_id: Annotated[int | None, Field(title="Row Id")] = None
    display_kind: Annotated[str | None, Field(title="Display Kind")] = None
    display_metadata: Annotated[Any, Field(title="Display Metadata")] = None
    name: Annotated[str | None, Field(title="Name")] = None
    context: Annotated[str | None, Field(title="Context")] = None
    args: Annotated[dict[str, Any] | None, Field(title="Args")] = None
    labels: Annotated[list[ToolLabel] | None, Field(title="Labels")] = None
    reasoning: Annotated[str | None, Field(title="Reasoning")] = None


class UndoIntent(RootModel[Literal["retry", "undo"]]):
    root: Annotated[Literal["retry", "undo"], Field(title="UndoIntent")]


class WaitBarrierTarget(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    type: Annotated[Literal["session", "pid"], Field(title="Type")]
    target: Annotated[str | int, Field(title="Target")]
    reason: Annotated[str, Field(title="Reason")] = ""


class WaitBarrierUntil(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    type: Annotated[Literal["until"], Field(title="Type")]
    until_at: Annotated[float, Field(title="Until At")]
    reason: Annotated[str, Field(title="Reason")] = ""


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


class CanonicalEventsResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    events: Annotated[list[CanonicalReplayEvent], Field(title="Events")]
    latest_seq: Annotated[int, Field(title="Latest Seq")]
    last_sequence: Annotated[int, Field(title="Last Sequence")]
    epoch: Annotated[str, Field(title="Epoch")]
    replay_epoch: Annotated[str, Field(title="Replay Epoch")]
    truncated: Annotated[bool, Field(title="Truncated")]
    snapshot_required: Annotated[bool, Field(title="Snapshot Required")]
    count: Annotated[int, Field(title="Count")]
    open_requests: Annotated[
        list[OpenRequestEntry] | None, Field(title="Open Requests")
    ] = None


class CanonicalListResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    sessions: Annotated[list[CanonicalSessionListRow], Field(title="Sessions")]
    scope: Annotated[Literal["stored", "live"], Field(title="Scope")]
    next_cursor: Annotated[str | None, Field(title="Next Cursor")] = None


class CanonicalPendingAdmission(BaseModel):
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
    input_id: Annotated[str, Field(title="Input Id")]
    text: Annotated[str, Field(title="Text")]
    controls: Annotated[
        list[Literal["steer", "replace"]] | None, Field(title="Controls")
    ] = None
    steering: Annotated[bool | None, Field(title="Steering")] = None


class CanonicalSessionHandle(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ref: CanonicalSessionRef
    instance_id: Annotated[str, Field(title="Instance Id")]
    authority_epoch: Annotated[int, Field(title="Authority Epoch")]
    revision: Annotated[int, Field(title="Revision")]
    execution_generation: Annotated[int, Field(title="Execution Generation")]
    execution_state: Annotated[
        Literal["idle", "running", "waiting", "unknown", "terminal"],
        Field(title="Execution State"),
    ]


class CanonicalSessionInfo(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    provider: Annotated[str | None, Field(title="Provider")] = None
    tools: Annotated[dict[str, list[str]] | None, Field(title="Tools")] = None
    skills: Annotated[dict[str, list[str]] | None, Field(title="Skills")] = None
    mcp_servers: Annotated[list[McpServerStatus] | None, Field(title="Mcp Servers")] = (
        None
    )
    version: Annotated[str | None, Field(title="Version")] = None
    release_date: Annotated[str | None, Field(title="Release Date")] = None
    update_behind: Annotated[Any, Field(title="Update Behind")] = None
    update_command: Annotated[str | None, Field(title="Update Command")] = None
    branch: Annotated[str | None, Field(title="Branch")] = None
    project: ProjectRef | None = None
    system_prompt: Annotated[str | None, Field(title="System Prompt")] = None
    context_length: Annotated[int | None, Field(title="Context Length")] = None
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
    source: Annotated[str, Field(title="Source")]
    model: Annotated[str | None, Field(title="Model")] = None
    lazy: Annotated[bool, Field(title="Lazy")]
    profile_id: Annotated[str, Field(title="Profile Id")]
    desktop_protocol: Annotated[str, Field(title="Desktop Protocol")]
    profile_name: Annotated[str, Field(title="Profile Name")]
    cwd: Annotated[str | None, Field(title="Cwd")] = None
    edit_approval_policy: Annotated[
        Literal["ask", "workspace_session", "session"] | None,
        Field(title="Edit Approval Policy"),
    ] = None
    launch_request: Annotated[dict[str, Any] | None, Field(title="Launch Request")] = (
        None
    )
    client: CanonicalClientLabel | None = None
    reasoning_effort: Annotated[str | None, Field(title="Reasoning Effort")] = None
    reasoning_effort_wire: Annotated[
        str | None, Field(title="Reasoning Effort Wire")
    ] = None
    service_tier: Annotated[str | None, Field(title="Service Tier")] = None
    fast: Annotated[bool | None, Field(title="Fast")] = None
    title: Annotated[str | None, Field(title="Title")] = None
    archived: Annotated[bool | None, Field(title="Archived")] = None
    started_at: Annotated[float | None, Field(title="Started At")] = None
    last_active_at: Annotated[float | None, Field(title="Last Active At")] = None
    yolo: Annotated[bool | None, Field(title="Yolo")] = None
    api_mode: Annotated[str | None, Field(title="Api Mode")] = None
    tool_count: Annotated[int | None, Field(title="Tool Count")] = None
    credential_hint: Annotated[str | None, Field(title="Credential Hint")] = None
    config_warning: Annotated[str | None, Field(title="Config Warning")] = None


class CanonicalSnapshotInfo(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    provider: Annotated[str | None, Field(title="Provider")] = None
    tools: Annotated[dict[str, list[str]] | None, Field(title="Tools")] = None
    skills: Annotated[dict[str, list[str]] | None, Field(title="Skills")] = None
    mcp_servers: Annotated[list[McpServerStatus] | None, Field(title="Mcp Servers")] = (
        None
    )
    version: Annotated[str | None, Field(title="Version")] = None
    release_date: Annotated[str | None, Field(title="Release Date")] = None
    update_behind: Annotated[Any, Field(title="Update Behind")] = None
    update_command: Annotated[str | None, Field(title="Update Command")] = None
    branch: Annotated[str | None, Field(title="Branch")] = None
    project: ProjectRef | None = None
    system_prompt: Annotated[str | None, Field(title="System Prompt")] = None
    context_length: Annotated[int | None, Field(title="Context Length")] = None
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
    desktop_protocol: Annotated[
        Literal["hermes-gateway-v1"], Field(title="Desktop Protocol")
    ]
    source: Annotated[str | None, Field(title="Source")] = None
    model: Annotated[str | None, Field(title="Model")] = None
    lazy: Annotated[bool | None, Field(title="Lazy")] = None
    profile_id: Annotated[str | None, Field(title="Profile Id")] = None
    profile_name: Annotated[str | None, Field(title="Profile Name")] = None
    cwd: Annotated[str | None, Field(title="Cwd")] = None
    edit_approval_policy: Annotated[
        Literal["ask", "workspace_session", "session"] | None,
        Field(title="Edit Approval Policy"),
    ] = None
    launch_request: Annotated[dict[str, Any] | None, Field(title="Launch Request")] = (
        None
    )
    client: CanonicalClientLabel | None = None
    reasoning_effort: Annotated[str | None, Field(title="Reasoning Effort")] = None
    reasoning_effort_wire: Annotated[
        str | None, Field(title="Reasoning Effort Wire")
    ] = None
    service_tier: Annotated[str | None, Field(title="Service Tier")] = None
    fast: Annotated[bool | None, Field(title="Fast")] = None
    title: Annotated[str | None, Field(title="Title")] = None
    archived: Annotated[bool | None, Field(title="Archived")] = None
    started_at: Annotated[float | None, Field(title="Started At")] = None
    last_active_at: Annotated[float | None, Field(title="Last Active At")] = None
    yolo: Annotated[bool | None, Field(title="Yolo")] = None
    api_mode: Annotated[str | None, Field(title="Api Mode")] = None
    tool_count: Annotated[int | None, Field(title="Tool Count")] = None
    credential_hint: Annotated[str | None, Field(title="Credential Hint")] = None
    config_warning: Annotated[str | None, Field(title="Config Warning")] = None


class GoalSnapshot(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    title: Annotated[str, Field(title="Title")]
    status: Annotated[str, Field(title="Status")]
    turns_used: Annotated[int, Field(title="Turns Used")]
    max_turns: Annotated[int, Field(title="Max Turns")]
    contract: GoalContractSnapshot
    subgoals: Annotated[list[str], Field(title="Subgoals")]
    gates: Annotated[list[GoalGateSnapshot], Field(title="Gates")]
    created_at: Annotated[float | None, Field(title="Created At")] = None
    updated_at: Annotated[float | None, Field(title="Updated At")] = None
    paused_reason: Annotated[str | None, Field(title="Paused Reason")] = None
    last_verdict: Annotated[str | None, Field(title="Last Verdict")] = None
    last_reason: Annotated[str | None, Field(title="Last Reason")] = None
    wait_barrier: Annotated[
        WaitBarrierUntil | WaitBarrierTarget | None, Field(title="Wait Barrier")
    ] = None


class SessionControlSnapshot(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    goal: GoalSnapshot | None
    loop: LoopSnapshot | None
    heartbeat: HeartbeatSnapshot | None
    revision: Annotated[str, Field(title="Revision")]
    updated_at: Annotated[float, Field(title="Updated At")]


class SessionControlUpdatePayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    control: SessionControlSnapshot


class SessionCwdSetResult(BaseModel):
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


class SessionHistoryResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    count: Annotated[int, Field(title="Count")]
    messages: Annotated[list[TranscriptMessage], Field(title="Messages")]


class SessionListResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    sessions: Annotated[list[SessionListRow], Field(title="Sessions")]


class SessionResumeResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    message_count: Annotated[int, Field(title="Message Count")]
    messages: Annotated[list[TranscriptMessage], Field(title="Messages")]
    info: SessionLiveInfo
    stored_session_id: Annotated[str | None, Field(title="Stored Session Id")] = None
    resumed: Annotated[str | None, Field(title="Resumed")] = None
    session_key: Annotated[str | None, Field(title="Session Key")] = None
    messages_omitted: Annotated[bool | None, Field(title="Messages Omitted")] = None
    hydrating: Annotated[bool | None, Field(title="Hydrating")] = None
    running: Annotated[bool | None, Field(title="Running")] = None
    turn_started_at: Annotated[float | None, Field(title="Turn Started At")] = None
    started_at: Annotated[float | None, Field(title="Started At")] = None
    status: Annotated[str | None, Field(title="Status")] = None
    inflight: InflightTurn | None = None
    queued: QueuedPrompt | None = None
    pending_approval: PendingApproval | None = None
    open_requests: Annotated[
        list[OpenRequestEntry] | None, Field(title="Open Requests")
    ] = None
    pending_connection: ConnectionRequestPayload | None = None
    todo_state: TodoState | None = None
    auto_continue: AutoContinue | None = None


class SessionUndoResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    removed: Annotated[int, Field(title="Removed")]
    undo_hint: UndoRollbackHint | None = None


class SessionUsagePayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    usage: Usage | None = None
    input_tokens: Annotated[int | None, Field(title="Input Tokens")] = None
    output_tokens: Annotated[int | None, Field(title="Output Tokens")] = None
    cache_read_tokens: Annotated[int | None, Field(title="Cache Read Tokens")] = None
    cache_write_tokens: Annotated[int | None, Field(title="Cache Write Tokens")] = None
    prompt_tokens: Annotated[int | None, Field(title="Prompt Tokens")] = None
    completion_tokens: Annotated[int | None, Field(title="Completion Tokens")] = None
    total_tokens: Annotated[int | None, Field(title="Total Tokens")] = None
    reasoning_tokens: Annotated[int | None, Field(title="Reasoning Tokens")] = None
    api_calls: Annotated[int | None, Field(title="Api Calls")] = None
    last_prompt_tokens: Annotated[int | None, Field(title="Last Prompt Tokens")] = None
    context_tokens: Annotated[int | None, Field(title="Context Tokens")] = None
    context_length: Annotated[int | None, Field(title="Context Length")] = None
    config_context_length: Annotated[
        int | None, Field(title="Config Context Length")
    ] = None
    context_source: Annotated[str | None, Field(title="Context Source")] = None
    compression_count: Annotated[int | None, Field(title="Compression Count")] = None
    avg_latency_s: Annotated[float | None, Field(title="Avg Latency S")] = None
    tokens_per_s: Annotated[float | None, Field(title="Tokens Per S")] = None
    last_turn_tokens: Annotated[int | None, Field(title="Last Turn Tokens")] = None
    rate_limit: Annotated[dict[str, Any] | None, Field(title="Rate Limit")] = None
    active_subagents: Annotated[int | None, Field(title="Active Subagents")] = None
    model: Annotated[str | None, Field(title="Model")] = None
    provider: Annotated[str | None, Field(title="Provider")] = None
    fallback_model: Annotated[str | None, Field(title="Fallback Model")] = None
    plan_gauge: PlanGauge | None = None


class StoredTranscriptRow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    role: Annotated[str, Field(title="Role")]
    text: Annotated[str | None, Field(title="Text")] = None
    content: Annotated[Any, Field(title="Content")] = None
    tool_call_id: Annotated[str | None, Field(title="Tool Call Id")] = None
    timestamp: Annotated[float | None, Field(title="Timestamp")] = None
    row_id: Annotated[int | None, Field(title="Row Id")] = None
    display_kind: Annotated[str | None, Field(title="Display Kind")] = None
    display_metadata: Annotated[Any, Field(title="Display Metadata")] = None
    name: Annotated[str | None, Field(title="Name")] = None
    context: Annotated[str | None, Field(title="Context")] = None
    args: Annotated[dict[str, Any] | None, Field(title="Args")] = None
    labels: Annotated[list[ToolLabel] | None, Field(title="Labels")] = None
    reasoning: Annotated[str | None, Field(title="Reasoning")] = None
    row_kind: Annotated[Literal["message", "compaction"], Field(title="Row Kind")]
    compacted_messages: Annotated[int | None, Field(title="Compacted Messages")] = None
    truncated: Annotated[bool | None, Field(title="Truncated")] = None


class CanonicalSnapshot(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    stored_session_id: Annotated[str, Field(title="Stored Session Id")]
    messages: Annotated[list[TranscriptMessage], Field(title="Messages")]
    messages_omitted: Annotated[bool | None, Field(title="Messages Omitted")] = None
    display_messages: Annotated[
        list[TranscriptMessage] | None, Field(title="Display Messages")
    ] = None
    message_count: Annotated[int, Field(title="Message Count")]
    running: Annotated[bool, Field(title="Running")]
    authority_epoch: Annotated[int, Field(title="Authority Epoch")]
    replay_epoch: Annotated[str, Field(title="Replay Epoch")]
    last_sequence: Annotated[int, Field(title="Last Sequence")]
    subscription_id: Annotated[str, Field(title="Subscription Id")]
    revision: Annotated[int, Field(title="Revision")]
    execution_generation: Annotated[int, Field(title="Execution Generation")]
    pending: Annotated[list[CanonicalPendingAdmission], Field(title="Pending")]
    prompts: Annotated[list[CanonicalPendingPrompt], Field(title="Prompts")]
    info: CanonicalSnapshotInfo
    pending_connection: ConnectionRequestPayload | None = None
    todo_state: TodoState | None = None
    open_requests: Annotated[
        list[OpenRequestEntry] | None, Field(title="Open Requests")
    ] = None


class SessionActivateResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    message_count: Annotated[int, Field(title="Message Count")]
    messages: Annotated[list[TranscriptMessage], Field(title="Messages")]
    info: SessionLiveInfo
    stored_session_id: Annotated[str | None, Field(title="Stored Session Id")] = None
    resumed: Annotated[str | None, Field(title="Resumed")] = None
    session_key: Annotated[str | None, Field(title="Session Key")] = None
    messages_omitted: Annotated[bool | None, Field(title="Messages Omitted")] = None
    hydrating: Annotated[bool | None, Field(title="Hydrating")] = None
    running: Annotated[bool | None, Field(title="Running")] = None
    turn_started_at: Annotated[float | None, Field(title="Turn Started At")] = None
    started_at: Annotated[float | None, Field(title="Started At")] = None
    status: Annotated[str | None, Field(title="Status")] = None
    inflight: InflightTurn | None = None
    queued: QueuedPrompt | None = None
    pending_approval: PendingApproval | None = None
    open_requests: Annotated[
        list[OpenRequestEntry] | None, Field(title="Open Requests")
    ] = None
    pending_connection: ConnectionRequestPayload | None = None
    todo_state: TodoState | None = None
    auto_continue: AutoContinue | None = None


class SessionBranchResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    stored_session_id: Annotated[str, Field(title="Stored Session Id")]
    title: Annotated[str, Field(title="Title")]
    parent: Annotated[str, Field(title="Parent")]
    message_count: Annotated[int, Field(title="Message Count")]
    messages: Annotated[list[TranscriptMessage], Field(title="Messages")]
    info: SessionLiveInfo


class SessionBranchStoredResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    stored_session_id: Annotated[str, Field(title="Stored Session Id")]
    message_count: Annotated[int, Field(title="Message Count")]
    messages_omitted: Annotated[bool, Field(title="Messages Omitted")]
    info: SessionLiveInfo


class SessionBranchWholeResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    stored_session_id: Annotated[str, Field(title="Stored Session Id")]
    title: Annotated[str, Field(title="Title")]
    parent: Annotated[str, Field(title="Parent")]
    message_count: Annotated[int, Field(title="Message Count")]
    messages_omitted: Annotated[bool, Field(title="Messages Omitted")]
    info: SessionLiveInfo


class SessionCompressResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    status: Annotated[str | None, Field(title="Status")] = None
    removed: Annotated[int | None, Field(title="Removed")] = None
    before_messages: Annotated[int | None, Field(title="Before Messages")] = None
    after_messages: Annotated[int | None, Field(title="After Messages")] = None
    before_tokens: Annotated[int | None, Field(title="Before Tokens")] = None
    after_tokens: Annotated[int | None, Field(title="After Tokens")] = None
    summary: CompressionSummary | None = None
    usage: Usage | None = None
    info: SessionLiveInfo | None = None
    messages: Annotated[list[TranscriptMessage] | None, Field(title="Messages")] = None
    compressed: Annotated[bool | None, Field(title="Compressed")] = None
    lock_held: Annotated[bool | None, Field(title="Lock Held")] = None
    message: Annotated[str | None, Field(title="Message")] = None
    turn_isolation: Annotated[bool | None, Field(title="Turn Isolation")] = None
    host_ack: Annotated[dict[str, Any] | None, Field(title="Host Ack")] = None


class SessionControlReadResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    control: SessionControlSnapshot


class SessionControlResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    control: SessionControlSnapshot
    dispatch: SessionControlDispatch


class SessionCreateResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    stored_session_id: Annotated[str, Field(title="Stored Session Id")]
    message_count: Annotated[int, Field(title="Message Count")]
    messages: Annotated[list[TranscriptMessage], Field(title="Messages")]
    info: SessionLiveInfo


class StoredTranscriptResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    rows: Annotated[list[StoredTranscriptRow], Field(title="Rows")]
    next_cursor: Annotated[str | None, Field(title="Next Cursor")]
    reset: Annotated[bool, Field(title="Reset")]
    subagent_id: Annotated[str | None, Field(title="Subagent Id")] = None
    available: Annotated[bool | None, Field(title="Available")] = None
    running: Annotated[bool | None, Field(title="Running")] = None
    child_session_id: Annotated[str | None, Field(title="Child Session Id")] = None
