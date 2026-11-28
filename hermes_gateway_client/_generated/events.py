# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from collections.abc import Awaitable, Callable
from typing import Any, Literal, overload

from . import models

Unsubscribe = Callable[[], None]


class Subscriptions:
    def _register(
        self, kind: str, name: str, handler: Callable[..., Any]
    ) -> Unsubscribe:
        raise NotImplementedError

    @overload
    def on(
        self, name: Literal["agent.print"]
    ) -> Callable[
        [Callable[[models.AgentPrintPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["agent.terminal.output"]
    ) -> Callable[
        [Callable[[models.TerminalOutputPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["approval.cancelled"]
    ) -> Callable[
        [Callable[[models.ApprovalCancelledPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["background.complete"]
    ) -> Callable[
        [Callable[[models.SideAgentCompletePayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["billing.step_up.verification"]
    ) -> Callable[
        [Callable[[models.BillingStepUpVerificationPayload], Awaitable[None]]],
        Unsubscribe,
    ]: ...
    @overload
    def on(
        self, name: Literal["bot_relay.outbox.pending"]
    ) -> Callable[
        [Callable[[models.ChangeSignalPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["browser.progress"]
    ) -> Callable[
        [Callable[[models.BrowserProgressPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["btw.complete"]
    ) -> Callable[
        [Callable[[models.SideAgentCompletePayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["connection.request"]
    ) -> Callable[
        [Callable[[models.ConnectionRequestPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["connection.update"]
    ) -> Callable[
        [Callable[[models.ConnectionUpdatePayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["cron.changed"]
    ) -> Callable[
        [Callable[[models.ChangeSignalPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["display.install.done"]
    ) -> Callable[
        [Callable[[models.DisplayInstallDonePayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["display.install.log"]
    ) -> Callable[
        [Callable[[models.DisplayInstallLogPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["display.lease"]
    ) -> Callable[
        [Callable[[models.DisplayLeasePayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["display.status"]
    ) -> Callable[
        [Callable[[models.DisplayStatusPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["error"]
    ) -> Callable[[Callable[[models.ErrorPayload], Awaitable[None]]], Unsubscribe]: ...
    @overload
    def on(
        self, name: Literal["free_tier.challenge"]
    ) -> Callable[
        [Callable[[models.FreeTierChallengePayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["gateway.ready"]
    ) -> Callable[
        [Callable[[models.GatewayReadyPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["groups.changed"]
    ) -> Callable[
        [Callable[[models.GroupsChangedPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["message.complete"]
    ) -> Callable[
        [Callable[[models.MessageCompletePayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["message.delta"]
    ) -> Callable[
        [Callable[[models.MessageDeltaPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["message.interim"]
    ) -> Callable[
        [Callable[[models.MessageInterimPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["message.reaction"]
    ) -> Callable[
        [Callable[[models.MessageReactionPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["message.start"]
    ) -> Callable[
        [Callable[[models.MessageStartPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["moa.aggregating"]
    ) -> Callable[
        [Callable[[models.MoaAggregatingPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["moa.phase"]
    ) -> Callable[
        [Callable[[models.MoaPhasePayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["moa.progress"]
    ) -> Callable[
        [Callable[[models.MoaProgressPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["moa.reference"]
    ) -> Callable[
        [Callable[[models.MoaReferencePayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["notice"]
    ) -> Callable[[Callable[[models.NoticePayload], Awaitable[None]]], Unsubscribe]: ...
    @overload
    def on(
        self, name: Literal["notification.clear"]
    ) -> Callable[
        [Callable[[models.NotificationClearPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["notification.show"]
    ) -> Callable[
        [Callable[[models.NotificationShowPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["onboarding.ended"]
    ) -> Callable[
        [Callable[[models.OnboardingEndedPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["pairing.changed"]
    ) -> Callable[
        [Callable[[models.ChangeSignalPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["pane.reveal"]
    ) -> Callable[
        [Callable[[models.PaneRevealPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["pet.changed"]
    ) -> Callable[
        [Callable[[models.PetChangedPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["pet.generate.progress"]
    ) -> Callable[
        [Callable[[models.PetGenerateProgressPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["pet.hatch.progress"]
    ) -> Callable[
        [Callable[[models.PetHatchProgressPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["platforms.changed"]
    ) -> Callable[
        [Callable[[models.ChangeSignalPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["plugin.card"]
    ) -> Callable[
        [Callable[[models.PluginCardPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["preview.close"]
    ) -> Callable[
        [Callable[[models.PreviewClosePayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["preview.open"]
    ) -> Callable[
        [Callable[[models.PreviewOpenPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["preview.restart.complete"]
    ) -> Callable[
        [Callable[[models.SideAgentCompletePayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["preview.restart.progress"]
    ) -> Callable[
        [Callable[[models.PreviewRestartProgressPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["projects.changed"]
    ) -> Callable[
        [Callable[[models.ChangeSignalPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["reaction"]
    ) -> Callable[
        [Callable[[models.ReactionPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["reasoning.available"]
    ) -> Callable[
        [Callable[[models.StreamDeltaPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["reasoning.delta"]
    ) -> Callable[
        [Callable[[models.StreamDeltaPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["request.cancel"]
    ) -> Callable[
        [Callable[[models.RequestCancelPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["review.summary"]
    ) -> Callable[
        [Callable[[models.ReviewSummaryPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["session.control.update"]
    ) -> Callable[
        [Callable[[models.SessionControlUpdatePayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["session.info"]
    ) -> Callable[
        [Callable[[models.SessionLiveInfo], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["session.reclaimed"]
    ) -> Callable[
        [Callable[[models.SessionReclaimedPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["session.resume_progress"]
    ) -> Callable[
        [Callable[[models.SessionResumeProgressPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["session.title"]
    ) -> Callable[
        [Callable[[models.SessionTitlePayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["session.usage"]
    ) -> Callable[
        [Callable[[models.SessionUsagePayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["sessions.changed"]
    ) -> Callable[
        [Callable[[models.ChangeSignalPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["setup.ready"]
    ) -> Callable[
        [Callable[[models.SetupReadyPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["skills.changed"]
    ) -> Callable[
        [Callable[[models.ChangeSignalPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["skin.changed"]
    ) -> Callable[[Callable[[models.SkinPayload], Awaitable[None]]], Unsubscribe]: ...
    @overload
    def on(
        self, name: Literal["status.update"]
    ) -> Callable[
        [Callable[[models.StatusUpdatePayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["subagent.complete"]
    ) -> Callable[
        [Callable[[models.SubagentEventPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["subagent.progress"]
    ) -> Callable[
        [Callable[[models.SubagentEventPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["subagent.spawn_requested"]
    ) -> Callable[
        [Callable[[models.SubagentEventPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["subagent.start"]
    ) -> Callable[
        [Callable[[models.SubagentEventPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["subagent.thinking"]
    ) -> Callable[
        [Callable[[models.SubagentEventPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["subagent.tool"]
    ) -> Callable[
        [Callable[[models.SubagentEventPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["terminal.close"]
    ) -> Callable[
        [Callable[[models.TerminalClosePayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["thinking.delta"]
    ) -> Callable[
        [Callable[[models.StreamDeltaPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["tip.show"]
    ) -> Callable[
        [Callable[[models.TipShowPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["todo.updated"]
    ) -> Callable[
        [Callable[[models.TodoUpdatedPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["tool.complete"]
    ) -> Callable[
        [Callable[[models.ToolCompletePayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["tool.generating"]
    ) -> Callable[
        [Callable[[models.ToolGeneratingPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["tool.output_risk"]
    ) -> Callable[
        [Callable[[models.ToolOutputRiskPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["tool.progress"]
    ) -> Callable[
        [Callable[[models.ToolProgressPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["tool.start"]
    ) -> Callable[
        [Callable[[models.ToolStartPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["voice.interrupted"]
    ) -> Callable[
        [Callable[[models.VoiceInterruptedPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["voice.partial"]
    ) -> Callable[
        [Callable[[models.VoicePartialPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["voice.status"]
    ) -> Callable[
        [Callable[[models.VoiceStatusPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["voice.transcript"]
    ) -> Callable[
        [Callable[[models.VoiceTranscriptPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    @overload
    def on(
        self, name: Literal["wake.detected"]
    ) -> Callable[
        [Callable[[models.WakeDetectedPayload], Awaitable[None]]], Unsubscribe
    ]: ...
    def on(self, name: str) -> Callable[[Callable[..., Any]], Unsubscribe]:
        return lambda handler: self._register("on", name, handler)

    @overload
    def handle(
        self, name: Literal["approval"]
    ) -> Callable[
        [Callable[[models.ApprovalRequestParams], Awaitable[models.ApprovalResult]]],
        Unsubscribe,
    ]: ...
    @overload
    def handle(
        self, name: Literal["clarify"]
    ) -> Callable[
        [Callable[[models.ClarifyRequestParams], Awaitable[models.ClarifyResult]]],
        Unsubscribe,
    ]: ...
    @overload
    def handle(
        self, name: Literal["display.install.sudo"]
    ) -> Callable[
        [Callable[[models.DisplayInstallSudoParams], Awaitable[models.ValueResult]]],
        Unsubscribe,
    ]: ...
    @overload
    def handle(
        self, name: Literal["preview.act"]
    ) -> Callable[
        [Callable[[models.PreviewActRequestParams], Awaitable[models.ValueResult]]],
        Unsubscribe,
    ]: ...
    @overload
    def handle(
        self, name: Literal["preview.read"]
    ) -> Callable[
        [Callable[[models.ReadRangeRequestParams], Awaitable[models.ValueResult]]],
        Unsubscribe,
    ]: ...
    @overload
    def handle(
        self, name: Literal["secret"]
    ) -> Callable[
        [Callable[[models.SecretRequestParams], Awaitable[models.ValueResult]]],
        Unsubscribe,
    ]: ...
    @overload
    def handle(
        self, name: Literal["setup_beat"]
    ) -> Callable[
        [Callable[[models.SetupBeatRequestParams], Awaitable[models.SetupBeatResult]]],
        Unsubscribe,
    ]: ...
    @overload
    def handle(
        self, name: Literal["sudo"]
    ) -> Callable[
        [Callable[[models.SudoRequestParams], Awaitable[models.ValueResult]]],
        Unsubscribe,
    ]: ...
    @overload
    def handle(
        self, name: Literal["terminal.read"]
    ) -> Callable[
        [Callable[[models.ReadRangeRequestParams], Awaitable[models.ValueResult]]],
        Unsubscribe,
    ]: ...
    @overload
    def handle(
        self, name: Literal["theme.apply"]
    ) -> Callable[
        [Callable[[models.ThemeApplyRequestParams], Awaitable[models.ValueResult]]],
        Unsubscribe,
    ]: ...
    @overload
    def handle(
        self, name: Literal["theme.pick"]
    ) -> Callable[
        [Callable[[models.ThemePickRequestParams], Awaitable[models.ThemePickResult]]],
        Unsubscribe,
    ]: ...
    @overload
    def handle(
        self, name: Literal["tour"]
    ) -> Callable[
        [Callable[[models.TourRequestParams], Awaitable[models.ValueResult]]],
        Unsubscribe,
    ]: ...
    @overload
    def handle(
        self, name: Literal["vault.code"]
    ) -> Callable[
        [Callable[[models.VaultCodeRequestParams], Awaitable[models.ValueResult]]],
        Unsubscribe,
    ]: ...
    @overload
    def handle(
        self, name: Literal["vault.save_login"]
    ) -> Callable[
        [Callable[[models.VaultSaveLoginRequestParams], Awaitable[models.ValueResult]]],
        Unsubscribe,
    ]: ...
    @overload
    def handle(
        self, name: Literal["vault.unlock_prompt"]
    ) -> Callable[
        [Callable[[models.VaultUnlockRequestParams], Awaitable[models.ValueResult]]],
        Unsubscribe,
    ]: ...
    @overload
    def handle(
        self, name: Literal["window.read"]
    ) -> Callable[
        [Callable[[models.EmptyRequestParams], Awaitable[models.ValueResult]]],
        Unsubscribe,
    ]: ...
    def handle(self, name: str) -> Callable[[Callable[..., Any]], Unsubscribe]:
        return lambda handler: self._register("handle", name, handler)
