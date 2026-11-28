# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from collections.abc import Awaitable, Callable
from enum import StrEnum
from typing import Annotated, Literal, TypedDict

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.models import (
    AgentPrintPayload,
    ApprovalCancelledPayload,
    ApprovalRequestParams,
    ApprovalResult,
    BillingStepUpVerificationPayload,
    BrowserProgressPayload,
    ChangeSignalPayload,
    ClarifyRequestParams,
    ClarifyResult,
    ConnectionRequestPayload,
    ConnectionUpdatePayload,
    DisplayInstallDonePayload,
    DisplayInstallLogPayload,
    DisplayInstallSudoParams,
    DisplayLeasePayload,
    DisplayStatusPayload,
    EmptyRequestParams,
    ErrorPayload,
    FreeTierChallengePayload,
    GatewayReadyPayload,
    GroupsChangedPayload,
    MessageCompletePayload,
    MessageDeltaPayload,
    MessageInterimPayload,
    MessageReactionPayload,
    MessageStartPayload,
    MoaAggregatingPayload,
    MoaPhasePayload,
    MoaProgressPayload,
    MoaReferencePayload,
    NoticePayload,
    NotificationClearPayload,
    NotificationShowPayload,
    OnboardingEndedPayload,
    PaneRevealPayload,
    PetChangedPayload,
    PetGenerateProgressPayload,
    PetHatchProgressPayload,
    PluginCardPayload,
    PreviewActRequestParams,
    PreviewClosePayload,
    PreviewOpenPayload,
    PreviewRestartProgressPayload,
    ReactionPayload,
    ReadRangeRequestParams,
    RequestCancelPayload,
    ReviewSummaryPayload,
    SecretRequestParams,
    SessionControlUpdatePayload,
    SessionLiveInfo,
    SessionReclaimedPayload,
    SessionResumeProgressPayload,
    SessionTitlePayload,
    SessionUsagePayload,
    SetupBeatRequestParams,
    SetupBeatResult,
    SetupReadyPayload,
    SideAgentCompletePayload,
    SkinPayload,
    StatusUpdatePayload,
    StreamDeltaPayload,
    SubagentEventPayload,
    SudoRequestParams,
    TerminalClosePayload,
    TerminalOutputPayload,
    ThemeApplyRequestParams,
    ThemePickRequestParams,
    ThemePickResult,
    TipShowPayload,
    TodoUpdatedPayload,
    ToolCompletePayload,
    ToolGeneratingPayload,
    ToolOutputRiskPayload,
    ToolProgressPayload,
    ToolStartPayload,
    TourRequestParams,
    ValueResult,
    VaultCodeRequestParams,
    VaultSaveLoginRequestParams,
    VaultUnlockRequestParams,
    VoiceInterruptedPayload,
    VoicePartialPayload,
    VoiceStatusPayload,
    VoiceTranscriptPayload,
    WakeDetectedPayload,
)


class EventType(StrEnum):
    AGENT_PRINT = "agent.print"
    AGENT_TERMINAL_OUTPUT = "agent.terminal.output"
    APPROVAL_CANCELLED = "approval.cancelled"
    BACKGROUND_COMPLETE = "background.complete"
    BILLING_STEP_UP_VERIFICATION = "billing.step_up.verification"
    BOT_RELAY_OUTBOX_PENDING = "bot_relay.outbox.pending"
    BROWSER_PROGRESS = "browser.progress"
    BTW_COMPLETE = "btw.complete"
    CONNECTION_REQUEST = "connection.request"
    CONNECTION_UPDATE = "connection.update"
    CRON_CHANGED = "cron.changed"
    DISPLAY_INSTALL_DONE = "display.install.done"
    DISPLAY_INSTALL_LOG = "display.install.log"
    DISPLAY_LEASE = "display.lease"
    DISPLAY_STATUS = "display.status"
    ERROR = "error"
    FREE_TIER_CHALLENGE = "free_tier.challenge"
    GATEWAY_READY = "gateway.ready"
    GROUPS_CHANGED = "groups.changed"
    MESSAGE_COMPLETE = "message.complete"
    MESSAGE_DELTA = "message.delta"
    MESSAGE_INTERIM = "message.interim"
    MESSAGE_REACTION = "message.reaction"
    MESSAGE_START = "message.start"
    MOA_AGGREGATING = "moa.aggregating"
    MOA_PHASE = "moa.phase"
    MOA_PROGRESS = "moa.progress"
    MOA_REFERENCE = "moa.reference"
    NOTICE = "notice"
    NOTIFICATION_CLEAR = "notification.clear"
    NOTIFICATION_SHOW = "notification.show"
    ONBOARDING_ENDED = "onboarding.ended"
    PAIRING_CHANGED = "pairing.changed"
    PANE_REVEAL = "pane.reveal"
    PET_CHANGED = "pet.changed"
    PET_GENERATE_PROGRESS = "pet.generate.progress"
    PET_HATCH_PROGRESS = "pet.hatch.progress"
    PLATFORMS_CHANGED = "platforms.changed"
    PLUGIN_CARD = "plugin.card"
    PREVIEW_CLOSE = "preview.close"
    PREVIEW_OPEN = "preview.open"
    PREVIEW_RESTART_COMPLETE = "preview.restart.complete"
    PREVIEW_RESTART_PROGRESS = "preview.restart.progress"
    PROJECTS_CHANGED = "projects.changed"
    REACTION = "reaction"
    REASONING_AVAILABLE = "reasoning.available"
    REASONING_DELTA = "reasoning.delta"
    REQUEST_CANCEL = "request.cancel"
    REVIEW_SUMMARY = "review.summary"
    SESSION_CONTROL_UPDATE = "session.control.update"
    SESSION_INFO = "session.info"
    SESSION_RECLAIMED = "session.reclaimed"
    SESSION_RESUME_PROGRESS = "session.resume_progress"
    SESSION_TITLE = "session.title"
    SESSION_USAGE = "session.usage"
    SESSIONS_CHANGED = "sessions.changed"
    SETUP_READY = "setup.ready"
    SKILLS_CHANGED = "skills.changed"
    SKIN_CHANGED = "skin.changed"
    STATUS_UPDATE = "status.update"
    SUBAGENT_COMPLETE = "subagent.complete"
    SUBAGENT_PROGRESS = "subagent.progress"
    SUBAGENT_SPAWN_REQUESTED = "subagent.spawn_requested"
    SUBAGENT_START = "subagent.start"
    SUBAGENT_THINKING = "subagent.thinking"
    SUBAGENT_TOOL = "subagent.tool"
    TERMINAL_CLOSE = "terminal.close"
    THINKING_DELTA = "thinking.delta"
    TIP_SHOW = "tip.show"
    TODO_UPDATED = "todo.updated"
    TOOL_COMPLETE = "tool.complete"
    TOOL_GENERATING = "tool.generating"
    TOOL_OUTPUT_RISK = "tool.output_risk"
    TOOL_PROGRESS = "tool.progress"
    TOOL_START = "tool.start"
    VOICE_INTERRUPTED = "voice.interrupted"
    VOICE_PARTIAL = "voice.partial"
    VOICE_STATUS = "voice.status"
    VOICE_TRANSCRIPT = "voice.transcript"
    WAKE_DETECTED = "wake.detected"


class ServerRequestType(StrEnum):
    APPROVAL = "approval"
    CLARIFY = "clarify"
    DISPLAY_INSTALL_SUDO = "display.install.sudo"
    PREVIEW_ACT = "preview.act"
    PREVIEW_READ = "preview.read"
    SECRET = "secret"
    SETUP_BEAT = "setup_beat"
    SUDO = "sudo"
    TERMINAL_READ = "terminal.read"
    THEME_APPLY = "theme.apply"
    THEME_PICK = "theme.pick"
    TOUR = "tour"
    VAULT_CODE = "vault.code"
    VAULT_SAVE_LOGIN = "vault.save_login"
    VAULT_UNLOCK_PROMPT = "vault.unlock_prompt"
    WINDOW_READ = "window.read"


class EventEnvelope(BaseModel):
    model_config = ConfigDict(extra="allow")
    session_id: str | None = None
    admission_id: str | None = None


class AgentPrint(EventEnvelope):
    type: Literal[EventType.AGENT_PRINT] = EventType.AGENT_PRINT
    payload: AgentPrintPayload


class AgentTerminalOutput(EventEnvelope):
    type: Literal[EventType.AGENT_TERMINAL_OUTPUT] = EventType.AGENT_TERMINAL_OUTPUT
    payload: TerminalOutputPayload


class ApprovalCancelled(EventEnvelope):
    type: Literal[EventType.APPROVAL_CANCELLED] = EventType.APPROVAL_CANCELLED
    payload: ApprovalCancelledPayload


class BackgroundComplete(EventEnvelope):
    type: Literal[EventType.BACKGROUND_COMPLETE] = EventType.BACKGROUND_COMPLETE
    payload: SideAgentCompletePayload


class BillingStepUpVerification(EventEnvelope):
    type: Literal[EventType.BILLING_STEP_UP_VERIFICATION] = (
        EventType.BILLING_STEP_UP_VERIFICATION
    )
    payload: BillingStepUpVerificationPayload


class BotRelayOutboxPending(EventEnvelope):
    type: Literal[EventType.BOT_RELAY_OUTBOX_PENDING] = (
        EventType.BOT_RELAY_OUTBOX_PENDING
    )
    payload: ChangeSignalPayload


class BrowserProgress(EventEnvelope):
    type: Literal[EventType.BROWSER_PROGRESS] = EventType.BROWSER_PROGRESS
    payload: BrowserProgressPayload


class BtwComplete(EventEnvelope):
    type: Literal[EventType.BTW_COMPLETE] = EventType.BTW_COMPLETE
    payload: SideAgentCompletePayload


class ConnectionRequest(EventEnvelope):
    type: Literal[EventType.CONNECTION_REQUEST] = EventType.CONNECTION_REQUEST
    payload: ConnectionRequestPayload


class ConnectionUpdate(EventEnvelope):
    type: Literal[EventType.CONNECTION_UPDATE] = EventType.CONNECTION_UPDATE
    payload: ConnectionUpdatePayload


class CronChanged(EventEnvelope):
    type: Literal[EventType.CRON_CHANGED] = EventType.CRON_CHANGED
    payload: ChangeSignalPayload


class DisplayInstallDone(EventEnvelope):
    type: Literal[EventType.DISPLAY_INSTALL_DONE] = EventType.DISPLAY_INSTALL_DONE
    payload: DisplayInstallDonePayload


class DisplayInstallLog(EventEnvelope):
    type: Literal[EventType.DISPLAY_INSTALL_LOG] = EventType.DISPLAY_INSTALL_LOG
    payload: DisplayInstallLogPayload


class DisplayLease(EventEnvelope):
    type: Literal[EventType.DISPLAY_LEASE] = EventType.DISPLAY_LEASE
    payload: DisplayLeasePayload


class DisplayStatus(EventEnvelope):
    type: Literal[EventType.DISPLAY_STATUS] = EventType.DISPLAY_STATUS
    payload: DisplayStatusPayload


class Error(EventEnvelope):
    type: Literal[EventType.ERROR] = EventType.ERROR
    payload: ErrorPayload


class FreeTierChallenge(EventEnvelope):
    type: Literal[EventType.FREE_TIER_CHALLENGE] = EventType.FREE_TIER_CHALLENGE
    payload: FreeTierChallengePayload


class GatewayReady(EventEnvelope):
    type: Literal[EventType.GATEWAY_READY] = EventType.GATEWAY_READY
    payload: GatewayReadyPayload


class GroupsChanged(EventEnvelope):
    type: Literal[EventType.GROUPS_CHANGED] = EventType.GROUPS_CHANGED
    payload: GroupsChangedPayload


class MessageComplete(EventEnvelope):
    type: Literal[EventType.MESSAGE_COMPLETE] = EventType.MESSAGE_COMPLETE
    payload: MessageCompletePayload


class MessageDelta(EventEnvelope):
    type: Literal[EventType.MESSAGE_DELTA] = EventType.MESSAGE_DELTA
    payload: MessageDeltaPayload


class MessageInterim(EventEnvelope):
    type: Literal[EventType.MESSAGE_INTERIM] = EventType.MESSAGE_INTERIM
    payload: MessageInterimPayload


class MessageReaction(EventEnvelope):
    type: Literal[EventType.MESSAGE_REACTION] = EventType.MESSAGE_REACTION
    payload: MessageReactionPayload


class MessageStart(EventEnvelope):
    type: Literal[EventType.MESSAGE_START] = EventType.MESSAGE_START
    payload: MessageStartPayload


class MoaAggregating(EventEnvelope):
    type: Literal[EventType.MOA_AGGREGATING] = EventType.MOA_AGGREGATING
    payload: MoaAggregatingPayload


class MoaPhase(EventEnvelope):
    type: Literal[EventType.MOA_PHASE] = EventType.MOA_PHASE
    payload: MoaPhasePayload


class MoaProgress(EventEnvelope):
    type: Literal[EventType.MOA_PROGRESS] = EventType.MOA_PROGRESS
    payload: MoaProgressPayload


class MoaReference(EventEnvelope):
    type: Literal[EventType.MOA_REFERENCE] = EventType.MOA_REFERENCE
    payload: MoaReferencePayload


class Notice(EventEnvelope):
    type: Literal[EventType.NOTICE] = EventType.NOTICE
    payload: NoticePayload


class NotificationClear(EventEnvelope):
    type: Literal[EventType.NOTIFICATION_CLEAR] = EventType.NOTIFICATION_CLEAR
    payload: NotificationClearPayload


class NotificationShow(EventEnvelope):
    type: Literal[EventType.NOTIFICATION_SHOW] = EventType.NOTIFICATION_SHOW
    payload: NotificationShowPayload


class OnboardingEnded(EventEnvelope):
    type: Literal[EventType.ONBOARDING_ENDED] = EventType.ONBOARDING_ENDED
    payload: OnboardingEndedPayload


class PairingChanged(EventEnvelope):
    type: Literal[EventType.PAIRING_CHANGED] = EventType.PAIRING_CHANGED
    payload: ChangeSignalPayload


class PaneReveal(EventEnvelope):
    type: Literal[EventType.PANE_REVEAL] = EventType.PANE_REVEAL
    payload: PaneRevealPayload


class PetChanged(EventEnvelope):
    type: Literal[EventType.PET_CHANGED] = EventType.PET_CHANGED
    payload: PetChangedPayload


class PetGenerateProgress(EventEnvelope):
    type: Literal[EventType.PET_GENERATE_PROGRESS] = EventType.PET_GENERATE_PROGRESS
    payload: PetGenerateProgressPayload


class PetHatchProgress(EventEnvelope):
    type: Literal[EventType.PET_HATCH_PROGRESS] = EventType.PET_HATCH_PROGRESS
    payload: PetHatchProgressPayload


class PlatformsChanged(EventEnvelope):
    type: Literal[EventType.PLATFORMS_CHANGED] = EventType.PLATFORMS_CHANGED
    payload: ChangeSignalPayload


class PluginCard(EventEnvelope):
    type: Literal[EventType.PLUGIN_CARD] = EventType.PLUGIN_CARD
    payload: PluginCardPayload


class PreviewClose(EventEnvelope):
    type: Literal[EventType.PREVIEW_CLOSE] = EventType.PREVIEW_CLOSE
    payload: PreviewClosePayload


class PreviewOpen(EventEnvelope):
    type: Literal[EventType.PREVIEW_OPEN] = EventType.PREVIEW_OPEN
    payload: PreviewOpenPayload


class PreviewRestartComplete(EventEnvelope):
    type: Literal[EventType.PREVIEW_RESTART_COMPLETE] = (
        EventType.PREVIEW_RESTART_COMPLETE
    )
    payload: SideAgentCompletePayload


class PreviewRestartProgress(EventEnvelope):
    type: Literal[EventType.PREVIEW_RESTART_PROGRESS] = (
        EventType.PREVIEW_RESTART_PROGRESS
    )
    payload: PreviewRestartProgressPayload


class ProjectsChanged(EventEnvelope):
    type: Literal[EventType.PROJECTS_CHANGED] = EventType.PROJECTS_CHANGED
    payload: ChangeSignalPayload


class Reaction(EventEnvelope):
    type: Literal[EventType.REACTION] = EventType.REACTION
    payload: ReactionPayload


class ReasoningAvailable(EventEnvelope):
    type: Literal[EventType.REASONING_AVAILABLE] = EventType.REASONING_AVAILABLE
    payload: StreamDeltaPayload


class ReasoningDelta(EventEnvelope):
    type: Literal[EventType.REASONING_DELTA] = EventType.REASONING_DELTA
    payload: StreamDeltaPayload


class RequestCancel(EventEnvelope):
    type: Literal[EventType.REQUEST_CANCEL] = EventType.REQUEST_CANCEL
    payload: RequestCancelPayload


class ReviewSummary(EventEnvelope):
    type: Literal[EventType.REVIEW_SUMMARY] = EventType.REVIEW_SUMMARY
    payload: ReviewSummaryPayload


class SessionControlUpdate(EventEnvelope):
    type: Literal[EventType.SESSION_CONTROL_UPDATE] = EventType.SESSION_CONTROL_UPDATE
    payload: SessionControlUpdatePayload


class SessionInfo(EventEnvelope):
    type: Literal[EventType.SESSION_INFO] = EventType.SESSION_INFO
    payload: SessionLiveInfo


class SessionReclaimed(EventEnvelope):
    type: Literal[EventType.SESSION_RECLAIMED] = EventType.SESSION_RECLAIMED
    payload: SessionReclaimedPayload


class SessionResumeProgress(EventEnvelope):
    type: Literal[EventType.SESSION_RESUME_PROGRESS] = EventType.SESSION_RESUME_PROGRESS
    payload: SessionResumeProgressPayload


class SessionTitle(EventEnvelope):
    type: Literal[EventType.SESSION_TITLE] = EventType.SESSION_TITLE
    payload: SessionTitlePayload


class SessionUsage(EventEnvelope):
    type: Literal[EventType.SESSION_USAGE] = EventType.SESSION_USAGE
    payload: SessionUsagePayload


class SessionsChanged(EventEnvelope):
    type: Literal[EventType.SESSIONS_CHANGED] = EventType.SESSIONS_CHANGED
    payload: ChangeSignalPayload


class SetupReady(EventEnvelope):
    type: Literal[EventType.SETUP_READY] = EventType.SETUP_READY
    payload: SetupReadyPayload


class SkillsChanged(EventEnvelope):
    type: Literal[EventType.SKILLS_CHANGED] = EventType.SKILLS_CHANGED
    payload: ChangeSignalPayload


class SkinChanged(EventEnvelope):
    type: Literal[EventType.SKIN_CHANGED] = EventType.SKIN_CHANGED
    payload: SkinPayload


class StatusUpdate(EventEnvelope):
    type: Literal[EventType.STATUS_UPDATE] = EventType.STATUS_UPDATE
    payload: StatusUpdatePayload


class SubagentComplete(EventEnvelope):
    type: Literal[EventType.SUBAGENT_COMPLETE] = EventType.SUBAGENT_COMPLETE
    payload: SubagentEventPayload


class SubagentProgress(EventEnvelope):
    type: Literal[EventType.SUBAGENT_PROGRESS] = EventType.SUBAGENT_PROGRESS
    payload: SubagentEventPayload


class SubagentSpawnRequested(EventEnvelope):
    type: Literal[EventType.SUBAGENT_SPAWN_REQUESTED] = (
        EventType.SUBAGENT_SPAWN_REQUESTED
    )
    payload: SubagentEventPayload


class SubagentStart(EventEnvelope):
    type: Literal[EventType.SUBAGENT_START] = EventType.SUBAGENT_START
    payload: SubagentEventPayload


class SubagentThinking(EventEnvelope):
    type: Literal[EventType.SUBAGENT_THINKING] = EventType.SUBAGENT_THINKING
    payload: SubagentEventPayload


class SubagentTool(EventEnvelope):
    type: Literal[EventType.SUBAGENT_TOOL] = EventType.SUBAGENT_TOOL
    payload: SubagentEventPayload


class TerminalClose(EventEnvelope):
    type: Literal[EventType.TERMINAL_CLOSE] = EventType.TERMINAL_CLOSE
    payload: TerminalClosePayload


class ThinkingDelta(EventEnvelope):
    type: Literal[EventType.THINKING_DELTA] = EventType.THINKING_DELTA
    payload: StreamDeltaPayload


class TipShow(EventEnvelope):
    type: Literal[EventType.TIP_SHOW] = EventType.TIP_SHOW
    payload: TipShowPayload


class TodoUpdated(EventEnvelope):
    type: Literal[EventType.TODO_UPDATED] = EventType.TODO_UPDATED
    payload: TodoUpdatedPayload


class ToolComplete(EventEnvelope):
    type: Literal[EventType.TOOL_COMPLETE] = EventType.TOOL_COMPLETE
    payload: ToolCompletePayload


class ToolGenerating(EventEnvelope):
    type: Literal[EventType.TOOL_GENERATING] = EventType.TOOL_GENERATING
    payload: ToolGeneratingPayload


class ToolOutputRisk(EventEnvelope):
    type: Literal[EventType.TOOL_OUTPUT_RISK] = EventType.TOOL_OUTPUT_RISK
    payload: ToolOutputRiskPayload


class ToolProgress(EventEnvelope):
    type: Literal[EventType.TOOL_PROGRESS] = EventType.TOOL_PROGRESS
    payload: ToolProgressPayload


class ToolStart(EventEnvelope):
    type: Literal[EventType.TOOL_START] = EventType.TOOL_START
    payload: ToolStartPayload


class VoiceInterrupted(EventEnvelope):
    type: Literal[EventType.VOICE_INTERRUPTED] = EventType.VOICE_INTERRUPTED
    payload: VoiceInterruptedPayload


class VoicePartial(EventEnvelope):
    type: Literal[EventType.VOICE_PARTIAL] = EventType.VOICE_PARTIAL
    payload: VoicePartialPayload


class VoiceStatus(EventEnvelope):
    type: Literal[EventType.VOICE_STATUS] = EventType.VOICE_STATUS
    payload: VoiceStatusPayload


class VoiceTranscript(EventEnvelope):
    type: Literal[EventType.VOICE_TRANSCRIPT] = EventType.VOICE_TRANSCRIPT
    payload: VoiceTranscriptPayload


class WakeDetected(EventEnvelope):
    type: Literal[EventType.WAKE_DETECTED] = EventType.WAKE_DETECTED
    payload: WakeDetectedPayload


GatewayEvent = Annotated[
    AgentPrint
    | AgentTerminalOutput
    | ApprovalCancelled
    | BackgroundComplete
    | BillingStepUpVerification
    | BotRelayOutboxPending
    | BrowserProgress
    | BtwComplete
    | ConnectionRequest
    | ConnectionUpdate
    | CronChanged
    | DisplayInstallDone
    | DisplayInstallLog
    | DisplayLease
    | DisplayStatus
    | Error
    | FreeTierChallenge
    | GatewayReady
    | GroupsChanged
    | MessageComplete
    | MessageDelta
    | MessageInterim
    | MessageReaction
    | MessageStart
    | MoaAggregating
    | MoaPhase
    | MoaProgress
    | MoaReference
    | Notice
    | NotificationClear
    | NotificationShow
    | OnboardingEnded
    | PairingChanged
    | PaneReveal
    | PetChanged
    | PetGenerateProgress
    | PetHatchProgress
    | PlatformsChanged
    | PluginCard
    | PreviewClose
    | PreviewOpen
    | PreviewRestartComplete
    | PreviewRestartProgress
    | ProjectsChanged
    | Reaction
    | ReasoningAvailable
    | ReasoningDelta
    | RequestCancel
    | ReviewSummary
    | SessionControlUpdate
    | SessionInfo
    | SessionReclaimed
    | SessionResumeProgress
    | SessionTitle
    | SessionUsage
    | SessionsChanged
    | SetupReady
    | SkillsChanged
    | SkinChanged
    | StatusUpdate
    | SubagentComplete
    | SubagentProgress
    | SubagentSpawnRequested
    | SubagentStart
    | SubagentThinking
    | SubagentTool
    | TerminalClose
    | ThinkingDelta
    | TipShow
    | TodoUpdated
    | ToolComplete
    | ToolGenerating
    | ToolOutputRisk
    | ToolProgress
    | ToolStart
    | VoiceInterrupted
    | VoicePartial
    | VoiceStatus
    | VoiceTranscript
    | WakeDetected,
    Field(discriminator="type"),
]
ServerHandlers = TypedDict(
    "ServerHandlers",
    {
        "approval": Callable[[ApprovalRequestParams], Awaitable[ApprovalResult]],
        "clarify": Callable[[ClarifyRequestParams], Awaitable[ClarifyResult]],
        "display.install.sudo": Callable[
            [DisplayInstallSudoParams], Awaitable[ValueResult]
        ],
        "preview.act": Callable[[PreviewActRequestParams], Awaitable[ValueResult]],
        "preview.read": Callable[[ReadRangeRequestParams], Awaitable[ValueResult]],
        "secret": Callable[[SecretRequestParams], Awaitable[ValueResult]],
        "setup_beat": Callable[[SetupBeatRequestParams], Awaitable[SetupBeatResult]],
        "sudo": Callable[[SudoRequestParams], Awaitable[ValueResult]],
        "terminal.read": Callable[[ReadRangeRequestParams], Awaitable[ValueResult]],
        "theme.apply": Callable[[ThemeApplyRequestParams], Awaitable[ValueResult]],
        "theme.pick": Callable[[ThemePickRequestParams], Awaitable[ThemePickResult]],
        "tour": Callable[[TourRequestParams], Awaitable[ValueResult]],
        "vault.code": Callable[[VaultCodeRequestParams], Awaitable[ValueResult]],
        "vault.save_login": Callable[
            [VaultSaveLoginRequestParams], Awaitable[ValueResult]
        ],
        "vault.unlock_prompt": Callable[
            [VaultUnlockRequestParams], Awaitable[ValueResult]
        ],
        "window.read": Callable[[EmptyRequestParams], Awaitable[ValueResult]],
    },
    total=False,
)
__all__ = [
    "AgentPrint",
    "AgentTerminalOutput",
    "ApprovalCancelled",
    "BackgroundComplete",
    "BillingStepUpVerification",
    "BotRelayOutboxPending",
    "BrowserProgress",
    "BtwComplete",
    "ConnectionRequest",
    "ConnectionUpdate",
    "CronChanged",
    "DisplayInstallDone",
    "DisplayInstallLog",
    "DisplayLease",
    "DisplayStatus",
    "Error",
    "EventType",
    "FreeTierChallenge",
    "GatewayEvent",
    "GatewayReady",
    "GroupsChanged",
    "MessageComplete",
    "MessageDelta",
    "MessageInterim",
    "MessageReaction",
    "MessageStart",
    "MoaAggregating",
    "MoaPhase",
    "MoaProgress",
    "MoaReference",
    "Notice",
    "NotificationClear",
    "NotificationShow",
    "OnboardingEnded",
    "PairingChanged",
    "PaneReveal",
    "PetChanged",
    "PetGenerateProgress",
    "PetHatchProgress",
    "PlatformsChanged",
    "PluginCard",
    "PreviewClose",
    "PreviewOpen",
    "PreviewRestartComplete",
    "PreviewRestartProgress",
    "ProjectsChanged",
    "Reaction",
    "ReasoningAvailable",
    "ReasoningDelta",
    "RequestCancel",
    "ReviewSummary",
    "ServerHandlers",
    "ServerRequestType",
    "SessionControlUpdate",
    "SessionInfo",
    "SessionReclaimed",
    "SessionResumeProgress",
    "SessionTitle",
    "SessionUsage",
    "SessionsChanged",
    "SetupReady",
    "SkillsChanged",
    "SkinChanged",
    "StatusUpdate",
    "SubagentComplete",
    "SubagentProgress",
    "SubagentSpawnRequested",
    "SubagentStart",
    "SubagentThinking",
    "SubagentTool",
    "TerminalClose",
    "ThinkingDelta",
    "TipShow",
    "TodoUpdated",
    "ToolComplete",
    "ToolGenerating",
    "ToolOutputRisk",
    "ToolProgress",
    "ToolStart",
    "VoiceInterrupted",
    "VoicePartial",
    "VoiceStatus",
    "VoiceTranscript",
    "WakeDetected",
]
