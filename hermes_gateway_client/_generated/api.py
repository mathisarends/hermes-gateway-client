# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations
from collections.abc import Awaitable, Callable
from typing import cast, overload
from pydantic import BaseModel
from . import models as m

Invoke = Callable[[str, BaseModel, float], Awaitable[BaseModel]]

class _Namespace:
    def __init__(self, invoke: Invoke) -> None:
        self._invoke = invoke

class A2aAPI(_Namespace):

    async def forward(self, params: m.A2aForwardParams, *, timeout: float = 30) -> m.A2aForwardResult:
        return cast(m.A2aForwardResult, await self._invoke('a2a.forward', params, timeout))

class AgentsAPI(_Namespace):

    async def list(self, params: m.AgentsListParams, *, timeout: float = 30) -> m.AgentsListResult:
        return cast(m.AgentsListResult, await self._invoke('agents.list', params, timeout))

class ApprovalAPI(_Namespace):

    async def pending(self, params: m.ApprovalPendingParams, *, timeout: float = 30) -> m.ApprovalPendingResult:
        return cast(m.ApprovalPendingResult, await self._invoke('approval.pending', params, timeout))

    async def received(self, params: m.ApprovalReceivedParams, *, timeout: float = 30) -> m.ApprovalReceivedResult:
        return cast(m.ApprovalReceivedResult, await self._invoke('approval.received', params, timeout))

    @overload
    async def respond(self, params: m.ApprovalRespondParams, *, timeout: float = 30) -> m.ApprovalRespondResult: ...
    @overload
    async def respond(self, params: m.CanonicalApprovalParams, *, timeout: float = 30) -> m.PromptResponseResult: ...
    async def respond(self, params: m.ApprovalRespondParams | m.CanonicalApprovalParams, *, timeout: float = 30) -> m.ApprovalRespondResult | m.PromptResponseResult:
        return cast(m.ApprovalRespondResult | m.PromptResponseResult, await self._invoke('approval.respond', params, timeout))

class BillingAPI(_Namespace):

    async def auto_reload(self, params: m.BillingAutoReloadParams, *, timeout: float = 30) -> m.BillingMutationResult:
        return cast(m.BillingMutationResult, await self._invoke('billing.auto_reload', params, timeout))

    async def charge(self, params: m.BillingChargeParams, *, timeout: float = 30) -> m.BillingChargeResult:
        return cast(m.BillingChargeResult, await self._invoke('billing.charge', params, timeout))

    async def charge_status(self, params: m.BillingChargeStatusParams, *, timeout: float = 30) -> m.BillingChargeStatusResult:
        return cast(m.BillingChargeStatusResult, await self._invoke('billing.charge_status', params, timeout))

    async def keep_going_on_credits(self, params: m.BillingKeepGoingOnCreditsParams, *, timeout: float = 30) -> m.BillingMutationResult:
        return cast(m.BillingMutationResult, await self._invoke('billing.keep_going_on_credits', params, timeout))

    async def state(self, params: m.ProfileParams, *, timeout: float = 30) -> m.BillingStateResult:
        return cast(m.BillingStateResult, await self._invoke('billing.state', params, timeout))

    async def step_up(self, params: m.BillingStepUpParams, *, timeout: float = 30) -> m.BillingStepUpResult:
        return cast(m.BillingStepUpResult, await self._invoke('billing.step_up', params, timeout))

class BotDeliveryAPI(_Namespace):

    async def list(self, params: m.BotDeliveryListParams, *, timeout: float = 30) -> m.BotDeliveryListResult:
        return cast(m.BotDeliveryListResult, await self._invoke('bot_delivery.list', params, timeout))

class BotRelayAPI(_Namespace):

    async def cancel(self, params: m.CanonicalBotCancelParams, *, timeout: float = 30) -> m.CanonicalBotCancelResult:
        return cast(m.CanonicalBotCancelResult, await self._invoke('bot_relay.cancel', params, timeout))

    async def deliver(self, params: m.BotRelayDeliverParams | m.CanonicalBotDeliverParams, *, timeout: float = 30) -> m.BotRelayDeliverResult:
        return cast(m.BotRelayDeliverResult, await self._invoke('bot_relay.deliver', params, timeout))

    async def outbox_drain(self, params: m.BotRelayOutboxDrainParams, *, timeout: float = 30) -> m.BotRelayOutboxDrainResult:
        return cast(m.BotRelayOutboxDrainResult, await self._invoke('bot_relay.outbox.drain', params, timeout))

    async def reply(self, params: m.BotRelayReplyParams, *, timeout: float = 30) -> m.OkResult:
        return cast(m.OkResult, await self._invoke('bot_relay.reply', params, timeout))

    async def roster_sync(self, params: m.BotRelayRosterSyncParams, *, timeout: float = 30) -> m.BotRelayRosterSyncResult:
        return cast(m.BotRelayRosterSyncResult, await self._invoke('bot_relay.roster.sync', params, timeout))

    async def settle(self, params: m.CanonicalBotDeliverParams, *, timeout: float = 30) -> m.BotRelayDeliverResult:
        return cast(m.BotRelayDeliverResult, await self._invoke('bot_relay.settle', params, timeout))

class BrowserAPI(_Namespace):

    async def manage(self, params: m.BrowserManageParams, *, timeout: float = 30) -> m.BrowserManageResult:
        return cast(m.BrowserManageResult, await self._invoke('browser.manage', params, timeout))

class ClarifyAPI(_Namespace):

    async def lock(self, params: m.ClarifyLockParams, *, timeout: float = 30) -> m.ClarifyLockResult:
        return cast(m.ClarifyLockResult, await self._invoke('clarify.lock', params, timeout))

    async def respond(self, params: m.ClarifyRespondParams, *, timeout: float = 30) -> m.PromptResponseResult:
        return cast(m.PromptResponseResult, await self._invoke('clarify.respond', params, timeout))

class CliAPI(_Namespace):

    async def exec(self, params: m.CliExecParams, *, timeout: float = 30) -> m.CliExecResult:
        return cast(m.CliExecResult, await self._invoke('cli.exec', params, timeout))

class ClientAPI(_Namespace):

    async def activity(self, params: m.ClientActivityParams, *, timeout: float = 30) -> m.EmptyResult:
        return cast(m.EmptyResult, await self._invoke('client.activity', params, timeout))

    async def capabilities(self, params: m.ClientCapabilitiesParams, *, timeout: float = 30) -> m.ClientCapabilitiesResult:
        return cast(m.ClientCapabilitiesResult, await self._invoke('client.capabilities', params, timeout))

class ClipboardAPI(_Namespace):

    async def paste(self, params: m.ClipboardPasteParams, *, timeout: float = 30) -> m.AttachedImageResult:
        return cast(m.AttachedImageResult, await self._invoke('clipboard.paste', params, timeout))

class CommandAPI(_Namespace):

    async def dispatch(self, params: m.CommandDispatchParams, *, timeout: float = 30) -> m.CommandDispatchResult:
        return cast(m.CommandDispatchResult, await self._invoke('command.dispatch', params, timeout))

    async def observe(self, params: m.CommandObserveParams, *, timeout: float = 30) -> m.CommandObserveResult:
        return cast(m.CommandObserveResult, await self._invoke('command.observe', params, timeout))

    async def resolve(self, params: m.CommandResolveParams, *, timeout: float = 30) -> m.CommandResolveResult:
        return cast(m.CommandResolveResult, await self._invoke('command.resolve', params, timeout))

class CommandsAPI(_Namespace):

    async def catalog(self, params: m.CommandsCatalogParams, *, timeout: float = 30) -> m.CommandsCatalogResult:
        return cast(m.CommandsCatalogResult, await self._invoke('commands.catalog', params, timeout))

class CompleteAPI(_Namespace):

    async def path(self, params: m.CompletePathParams, *, timeout: float = 30) -> m.CompletionItemsResult:
        return cast(m.CompletionItemsResult, await self._invoke('complete.path', params, timeout))

    async def slash(self, params: m.CompleteSlashParams, *, timeout: float = 30) -> m.CompleteSlashResult:
        return cast(m.CompleteSlashResult, await self._invoke('complete.slash', params, timeout))

class ConfigAPI(_Namespace):

    async def get(self, params: m.ConfigGetParams, *, timeout: float = 30) -> m.ConfigGetResult | m.CanonicalConfigGetResult:
        return cast(m.ConfigGetResult | m.CanonicalConfigGetResult, await self._invoke('config.get', params, timeout))

    async def set(self, params: m.ConfigSetParams | m.CanonicalConfigSetParams, *, timeout: float = 30) -> m.ConfigSetResult:
        return cast(m.ConfigSetResult, await self._invoke('config.set', params, timeout))

    async def show(self, params: m.ConfigShowParams, *, timeout: float = 30) -> m.ConfigShowResult:
        return cast(m.ConfigShowResult, await self._invoke('config.show', params, timeout))

class ConnectionAPI(_Namespace):

    async def respond(self, params: m.ConnectionRespondParams, *, timeout: float = 30) -> m.ConnectionRespondResult:
        return cast(m.ConnectionRespondResult, await self._invoke('connection.respond', params, timeout))

class ConnectorsAPI(_Namespace):

    async def accounts(self, params: m.ConnectorAccountsParams, *, timeout: float = 30) -> m.ConnectorAccountsResult:
        return cast(m.ConnectorAccountsResult, await self._invoke('connectors.accounts', params, timeout))

    async def accounts_remove(self, params: m.ConnectorAccountsRemoveParams, *, timeout: float = 30) -> m.ConnectorAccountsRemoveResult:
        return cast(m.ConnectorAccountsRemoveResult, await self._invoke('connectors.accounts.remove', params, timeout))

    async def accounts_rename(self, params: m.ConnectorAccountsRenameParams, *, timeout: float = 30) -> m.ConnectorAccountRow:
        return cast(m.ConnectorAccountRow, await self._invoke('connectors.accounts.rename', params, timeout))

    async def catalog(self, params: m.ProfileParams, *, timeout: float = 30) -> m.ConnectorsCatalogResult:
        return cast(m.ConnectorsCatalogResult, await self._invoke('connectors.catalog', params, timeout))

    async def connect(self, params: m.ConnectorsConnectParams, *, timeout: float = 30) -> m.ConnectorsConnectResult:
        return cast(m.ConnectorsConnectResult, await self._invoke('connectors.connect', params, timeout))

    async def list(self, params: m.ConnectorsListParams, *, timeout: float = 30) -> m.ConnectorsListResult:
        return cast(m.ConnectorsListResult, await self._invoke('connectors.list', params, timeout))

    async def operation_status(self, params: m.ConnectionOperationParams, *, timeout: float = 30) -> m.ConnectionOperationStatus:
        return cast(m.ConnectionOperationStatus, await self._invoke('connectors.operation.status', params, timeout))

    async def operation_wake(self, params: m.ConnectionOperationParams, *, timeout: float = 30) -> m.ConnectionWakeResult:
        return cast(m.ConnectionWakeResult, await self._invoke('connectors.operation.wake', params, timeout))

    async def policy_get(self, params: m.ProfileParams, *, timeout: float = 30) -> m.ConnectorPolicyGetResult:
        return cast(m.ConnectorPolicyGetResult, await self._invoke('connectors.policy.get', params, timeout))

    async def policy_set(self, params: m.ConnectorPolicySetParams, *, timeout: float = 30) -> m.ConnectorPolicySetResult:
        return cast(m.ConnectorPolicySetResult, await self._invoke('connectors.policy.set', params, timeout))

    async def tools(self, params: m.ConnectorToolsParams, *, timeout: float = 30) -> m.ConnectorToolsResult:
        return cast(m.ConnectorToolsResult, await self._invoke('connectors.tools', params, timeout))

class CronAPI(_Namespace):

    async def cancel(self, params: m.CronAdmissionParams, *, timeout: float = 30) -> m.CronCancelResult:
        return cast(m.CronCancelResult, await self._invoke('cron.cancel', params, timeout))

    async def manage(self, params: m.CronManageParams, *, timeout: float = 30) -> m.CronManageResult:
        return cast(m.CronManageResult, await self._invoke('cron.manage', params, timeout))

    async def recover(self, params: m.CronRunParams, *, timeout: float = 30) -> m.CronStatusResult:
        return cast(m.CronStatusResult, await self._invoke('cron.recover', params, timeout))

    async def status(self, params: m.CronAdmissionParams, *, timeout: float = 30) -> m.CronStatusResult:
        return cast(m.CronStatusResult, await self._invoke('cron.status', params, timeout))

    async def submit(self, params: m.CronRunParams, *, timeout: float = 30) -> m.CronSubmitResult:
        return cast(m.CronSubmitResult, await self._invoke('cron.submit', params, timeout))

class DelegationAPI(_Namespace):

    async def pause(self, params: m.DelegationPauseParams, *, timeout: float = 30) -> m.DelegationPauseResult:
        return cast(m.DelegationPauseResult, await self._invoke('delegation.pause', params, timeout))

    async def status(self, params: m.ProfileParams, *, timeout: float = 30) -> m.DelegationStatusResult:
        return cast(m.DelegationStatusResult, await self._invoke('delegation.status', params, timeout))

class DiagnosticsAPI(_Namespace):

    async def share_nous(self, params: m.DiagnosticsShareNousParams, *, timeout: float = 30) -> m.DiagnosticsShareNousResult:
        return cast(m.DiagnosticsShareNousResult, await self._invoke('diagnostics.share_nous', params, timeout))

class DisplayAPI(_Namespace):

    async def install(self, params: m.ProfileParams, *, timeout: float = 30) -> m.DisplayInstallResult:
        return cast(m.DisplayInstallResult, await self._invoke('display.install', params, timeout))

    async def lease_acquire(self, params: m.DisplayLeaseAcquireParams, *, timeout: float = 30) -> m.DisplayLeaseResult:
        return cast(m.DisplayLeaseResult, await self._invoke('display.lease.acquire', params, timeout))

    async def lease_release(self, params: m.DisplayLeaseReleaseParams, *, timeout: float = 30) -> m.DisplayLeaseResult:
        return cast(m.DisplayLeaseResult, await self._invoke('display.lease.release', params, timeout))

    async def observe(self, params: m.DisplayObserveParams, *, timeout: float = 30) -> m.DisplayObserveResult:
        return cast(m.DisplayObserveResult, await self._invoke('display.observe', params, timeout))

    async def start(self, params: m.ProfileParams, *, timeout: float = 30) -> m.DisplayStatus:
        return cast(m.DisplayStatus, await self._invoke('display.start', params, timeout))

    async def status(self, params: m.ProfileParams, *, timeout: float = 30) -> m.DisplayStatus:
        return cast(m.DisplayStatus, await self._invoke('display.status', params, timeout))

    async def stop(self, params: m.DisplayStopParams, *, timeout: float = 30) -> m.DisplayStopResult:
        return cast(m.DisplayStopResult, await self._invoke('display.stop', params, timeout))

    async def switchSandboxImage(self, params: m.DisplaySwitchSandboxImageParams, *, timeout: float = 30) -> m.DisplaySwitchSandboxImageResult:
        return cast(m.DisplaySwitchSandboxImageResult, await self._invoke('display.switchSandboxImage', params, timeout))

    async def thumbnail(self, params: m.ProfileParams, *, timeout: float = 30) -> m.DisplayThumbnailResult:
        return cast(m.DisplayThumbnailResult, await self._invoke('display.thumbnail', params, timeout))

class FileAPI(_Namespace):

    async def attach(self, params: m.FileAttachParams, *, timeout: float = 30) -> m.FileAttachResult:
        return cast(m.FileAttachResult, await self._invoke('file.attach', params, timeout))

class FreeTierAPI(_Namespace):

    async def ack_notice(self, params: m.ProfileParams, *, timeout: float = 30) -> m.FreeTierAckNoticeResult:
        return cast(m.FreeTierAckNoticeResult, await self._invoke('free_tier.ack_notice', params, timeout))

    async def challenge_result(self, params: m.FreeTierChallengeResultParams, *, timeout: float = 30) -> m.FreeTierChallengeResult:
        return cast(m.FreeTierChallengeResult, await self._invoke('free_tier.challenge_result', params, timeout))

    async def claim_nudge(self, params: m.FreeTierClaimNudgeParams, *, timeout: float = 30) -> m.FreeTierClaimNudgeResult:
        return cast(m.FreeTierClaimNudgeResult, await self._invoke('free_tier.claim_nudge', params, timeout))

    async def provision(self, params: m.ProfileParams, *, timeout: float = 30) -> m.FreeTierProvisionResult:
        return cast(m.FreeTierProvisionResult, await self._invoke('free_tier.provision', params, timeout))

    async def status(self, params: m.ProfileParams, *, timeout: float = 30) -> m.FreeTierStatusResult:
        return cast(m.FreeTierStatusResult, await self._invoke('free_tier.status', params, timeout))

class GatewayAPI(_Namespace):

    async def capabilities(self, params: m.PingParams, *, timeout: float = 30) -> m.GatewayCapabilitiesResult:
        return cast(m.GatewayCapabilitiesResult, await self._invoke('gateway.capabilities', params, timeout))

class GroupsAPI(_Namespace):

    async def approve(self, params: m.GroupsApproveParams | m.CanonicalRoomApproveParams, *, timeout: float = 30) -> m.GroupsApproveResult:
        return cast(m.GroupsApproveResult, await self._invoke('groups.approve', params, timeout))

    async def attachment_download(self, params: m.GroupsAttachmentDownloadParams, *, timeout: float = 30) -> m.RoomAttachmentBytes:
        return cast(m.RoomAttachmentBytes, await self._invoke('groups.attachment.download', params, timeout))

    async def attachment_upload(self, params: m.GroupsAttachmentUploadParams, *, timeout: float = 30) -> m.RoomAttachment:
        return cast(m.RoomAttachment, await self._invoke('groups.attachment.upload', params, timeout))

    async def capabilities(self, params: m.GroupsCapabilitiesParams, *, timeout: float = 30) -> m.GroupsCapabilitiesResult:
        return cast(m.GroupsCapabilitiesResult, await self._invoke('groups.capabilities', params, timeout))

    async def context(self, params: m.GroupsContextParams, *, timeout: float = 30) -> m.GroupsContextResult:
        return cast(m.GroupsContextResult, await self._invoke('groups.context', params, timeout))

    async def continue_(self, params: m.GroupsContinueParams, *, timeout: float = 30) -> m.GroupsContinueResult:
        return cast(m.GroupsContinueResult, await self._invoke('groups.continue', params, timeout))

    async def create(self, params: m.GroupsCreateParams | m.CanonicalRoomCreateParams, *, timeout: float = 30) -> m.GroupsCreateResult:
        return cast(m.GroupsCreateResult, await self._invoke('groups.create', params, timeout))

    async def demote(self, params: m.GroupsDemoteParams, *, timeout: float = 30) -> m.GroupsDemoteResult:
        return cast(m.GroupsDemoteResult, await self._invoke('groups.demote', params, timeout))

    async def disband(self, params: m.GroupsDisbandParams, *, timeout: float = 30) -> m.GroupsDisbandResult:
        return cast(m.GroupsDisbandResult, await self._invoke('groups.disband', params, timeout))

    async def discard(self, params: m.GroupsDiscardParams, *, timeout: float = 30) -> m.GroupsDiscardResult:
        return cast(m.GroupsDiscardResult, await self._invoke('groups.discard', params, timeout))

    async def list(self, params: m.GroupsListParams, *, timeout: float = 30) -> m.GroupsListResult:
        return cast(m.GroupsListResult, await self._invoke('groups.list', params, timeout))

    async def log(self, params: m.GroupsLogParams, *, timeout: float = 30) -> m.GroupsLogResult:
        return cast(m.GroupsLogResult, await self._invoke('groups.log', params, timeout))

    async def peer_invite(self, params: m.GroupsPeerInviteParams | m.CanonicalGroupsPeerInviteParams, *, timeout: float = 30) -> m.GroupsPeerInviteResult:
        return cast(m.GroupsPeerInviteResult, await self._invoke('groups.peer.invite', params, timeout))

    async def peer_register(self, params: m.GroupsPeerRegisterParams | m.CanonicalGroupsPeerRegisterParams, *, timeout: float = 30) -> m.GroupsPeerRegisterResult:
        return cast(m.GroupsPeerRegisterResult, await self._invoke('groups.peer.register', params, timeout))

    async def peer_revoke(self, params: m.GroupsPeerRevokeParams | m.CanonicalGroupsPeerRevokeParams, *, timeout: float = 30) -> m.GroupsPeerRevokeResult:
        return cast(m.GroupsPeerRevokeResult, await self._invoke('groups.peer.revoke', params, timeout))

    async def promote(self, params: m.GroupsPromoteParams, *, timeout: float = 30) -> m.GroupsPromoteResult:
        return cast(m.GroupsPromoteResult, await self._invoke('groups.promote', params, timeout))

    async def rename(self, params: m.GroupsRenameParams, *, timeout: float = 30) -> m.GroupsRenameResult:
        return cast(m.GroupsRenameResult, await self._invoke('groups.rename', params, timeout))

    async def replica_state(self, params: m.GroupsReplicaStateParams, *, timeout: float = 30) -> m.GroupsReplicaStateResult:
        return cast(m.GroupsReplicaStateResult, await self._invoke('groups.replica_state', params, timeout))

    async def replicate(self, params: m.GroupsReplicateParams, *, timeout: float = 30) -> m.GroupsReplicateResult:
        return cast(m.GroupsReplicateResult, await self._invoke('groups.replicate', params, timeout))

    async def retry(self, params: m.GroupsRetryParams | m.CanonicalRoomAttemptParams, *, timeout: float = 30) -> m.GroupsRetryResult:
        return cast(m.GroupsRetryResult, await self._invoke('groups.retry', params, timeout))

    async def send(self, params: m.GroupsSendParams, *, timeout: float = 30) -> m.GroupsSendResult:
        return cast(m.GroupsSendResult, await self._invoke('groups.send', params, timeout))

    async def state(self, params: m.GroupsStateParams, *, timeout: float = 30) -> m.GroupsStateResult:
        return cast(m.GroupsStateResult, await self._invoke('groups.state', params, timeout))

    async def stop(self, params: m.GroupsStopParams, *, timeout: float = 30) -> m.GroupsStopResult:
        return cast(m.GroupsStopResult, await self._invoke('groups.stop', params, timeout))

class HandoffAPI(_Namespace):

    async def fail(self, params: m.HandoffFailParams, *, timeout: float = 30) -> m.HandoffFailResult:
        return cast(m.HandoffFailResult, await self._invoke('handoff.fail', params, timeout))

    async def request(self, params: m.HandoffRequestParams, *, timeout: float = 30) -> m.HandoffRequestResult:
        return cast(m.HandoffRequestResult, await self._invoke('handoff.request', params, timeout))

    async def state(self, params: m.SessionParams, *, timeout: float = 30) -> m.HandoffStateResult:
        return cast(m.HandoffStateResult, await self._invoke('handoff.state', params, timeout))

class I18nAPI(_Namespace):

    async def catalog(self, params: m.I18nCatalogParams, *, timeout: float = 30) -> m.I18nCatalogResult:
        return cast(m.I18nCatalogResult, await self._invoke('i18n.catalog', params, timeout))

    async def languages(self, params: m.ProfileParams, *, timeout: float = 30) -> m.I18nLanguagesResult:
        return cast(m.I18nLanguagesResult, await self._invoke('i18n.languages', params, timeout))

class ImageAPI(_Namespace):

    async def attach(self, params: m.ImageAttachParams, *, timeout: float = 30) -> m.AttachedImageResult:
        return cast(m.AttachedImageResult, await self._invoke('image.attach', params, timeout))

    async def attach_bytes(self, params: m.ImageAttachBytesParams, *, timeout: float = 30) -> m.AttachedImageResult | m.CanonicalAttachedImageResult:
        return cast(m.AttachedImageResult | m.CanonicalAttachedImageResult, await self._invoke('image.attach_bytes', params, timeout))

    async def detach(self, params: m.ImageDetachParams, *, timeout: float = 30) -> m.ImageDetachResult:
        return cast(m.ImageDetachResult, await self._invoke('image.detach', params, timeout))

    async def generate(self, params: m.ImageGenerateParams, *, timeout: float = 30) -> m.ImageGenerateResult:
        return cast(m.ImageGenerateResult, await self._invoke('image.generate', params, timeout))

    async def render(self, params: m.ImageRenderParams, *, timeout: float = 30) -> m.ImageRenderResult:
        return cast(m.ImageRenderResult, await self._invoke('image.render', params, timeout))

class InputAPI(_Namespace):

    async def detect_drop(self, params: m.InputDetectDropParams, *, timeout: float = 30) -> m.InputDetectDropResult:
        return cast(m.InputDetectDropResult, await self._invoke('input.detect_drop', params, timeout))

class InsightsAPI(_Namespace):

    async def get(self, params: m.InsightsGetParams, *, timeout: float = 30) -> m.InsightsGetResult:
        return cast(m.InsightsGetResult, await self._invoke('insights.get', params, timeout))

class KanbanAPI(_Namespace):

    async def run(self, params: m.KanbanRunParams, *, timeout: float = 30) -> m.KanbanRunResult:
        return cast(m.KanbanRunResult, await self._invoke('kanban.run', params, timeout))

class LearningAPI(_Namespace):

    async def delete(self, params: m.LearningNodeParams, *, timeout: float = 30) -> m.LearningMutationResult:
        return cast(m.LearningMutationResult, await self._invoke('learning.delete', params, timeout))

    async def detail(self, params: m.LearningNodeParams, *, timeout: float = 30) -> m.LearningDetailResult:
        return cast(m.LearningDetailResult, await self._invoke('learning.detail', params, timeout))

    async def edit(self, params: m.LearningEditParams, *, timeout: float = 30) -> m.LearningMutationResult:
        return cast(m.LearningMutationResult, await self._invoke('learning.edit', params, timeout))

    async def frames(self, params: m.LearningFramesParams, *, timeout: float = 30) -> m.LearningFramesResult:
        return cast(m.LearningFramesResult, await self._invoke('learning.frames', params, timeout))

class LlmAPI(_Namespace):

    async def oneshot(self, params: m.LlmOneshotParams, *, timeout: float = 30) -> m.LlmOneshotResult:
        return cast(m.LlmOneshotResult, await self._invoke('llm.oneshot', params, timeout))

class MachineAPI(_Namespace):

    async def facts(self, params: m.Params, *, timeout: float = 30) -> m.MachineFactsResult:
        return cast(m.MachineFactsResult, await self._invoke('machine.facts', params, timeout))

class McpAPI(_Namespace):

    async def catalog(self, params: m.ProfileParams, *, timeout: float = 30) -> m.McpCatalogResult:
        return cast(m.McpCatalogResult, await self._invoke('mcp.catalog', params, timeout))

    async def servers_add(self, params: m.McpServersAddParams, *, timeout: float = 30) -> m.McpServersAddResult:
        return cast(m.McpServersAddResult, await self._invoke('mcp.servers.add', params, timeout))

    async def servers_list(self, params: m.ProfileParams, *, timeout: float = 30) -> m.McpServersListResult:
        return cast(m.McpServersListResult, await self._invoke('mcp.servers.list', params, timeout))

    async def servers_oauth_callback(self, params: m.McpOauthCallbackParams, *, timeout: float = 30) -> m.McpOauthCallbackResult:
        return cast(m.McpOauthCallbackResult, await self._invoke('mcp.servers.oauth.callback', params, timeout))

    async def servers_oauth_cancel(self, params: m.McpOauthFlowParams, *, timeout: float = 30) -> m.McpOauthCancelResult:
        return cast(m.McpOauthCancelResult, await self._invoke('mcp.servers.oauth.cancel', params, timeout))

    async def servers_oauth_poll(self, params: m.McpOauthFlowParams, *, timeout: float = 30) -> m.McpOauthPollResult:
        return cast(m.McpOauthPollResult, await self._invoke('mcp.servers.oauth.poll', params, timeout))

    async def servers_oauth_start(self, params: m.McpOauthStartParams, *, timeout: float = 30) -> m.McpOauthStartResult:
        return cast(m.McpOauthStartResult, await self._invoke('mcp.servers.oauth.start', params, timeout))

    async def servers_remove(self, params: m.McpServerNameParams, *, timeout: float = 30) -> m.McpServersRemoveResult:
        return cast(m.McpServersRemoveResult, await self._invoke('mcp.servers.remove', params, timeout))

    async def servers_set_api_key(self, params: m.McpServersSetApiKeyParams, *, timeout: float = 30) -> m.McpServersSetApiKeyResult:
        return cast(m.McpServersSetApiKeyResult, await self._invoke('mcp.servers.set_api_key', params, timeout))

    async def servers_status(self, params: m.ProfileParams, *, timeout: float = 30) -> m.McpServersStatusResult:
        return cast(m.McpServersStatusResult, await self._invoke('mcp.servers.status', params, timeout))

    async def servers_test(self, params: m.McpServerNameParams, *, timeout: float = 30) -> m.McpServersTestResult:
        return cast(m.McpServersTestResult, await self._invoke('mcp.servers.test', params, timeout))

class MessageAPI(_Namespace):

    async def react(self, params: m.MessageReactParams, *, timeout: float = 30) -> m.MessageReactResult:
        return cast(m.MessageReactResult, await self._invoke('message.react', params, timeout))

class ModelAPI(_Namespace):

    async def disconnect(self, params: m.ModelDisconnectParams, *, timeout: float = 30) -> m.ModelDisconnectResult:
        return cast(m.ModelDisconnectResult, await self._invoke('model.disconnect', params, timeout))

    async def options(self, params: m.ModelOptionsParams, *, timeout: float = 30) -> m.ModelOptionsResult:
        return cast(m.ModelOptionsResult, await self._invoke('model.options', params, timeout))

    async def save_key(self, params: m.ModelSaveKeyParams, *, timeout: float = 30) -> m.ModelSaveKeyResult:
        return cast(m.ModelSaveKeyResult, await self._invoke('model.save_key', params, timeout))

class OnboardingAPI(_Namespace):

    async def set_run(self, params: m.OnboardingSetRunParams, *, timeout: float = 30) -> m.OnboardingRunStateResult:
        return cast(m.OnboardingRunStateResult, await self._invoke('onboarding.set_run', params, timeout))

    async def skip(self, params: m.OnboardingSkipParams, *, timeout: float = 30) -> m.OnboardingSkipResult:
        return cast(m.OnboardingSkipResult, await self._invoke('onboarding.skip', params, timeout))

    async def start(self, params: m.OnboardingStartParams, *, timeout: float = 30) -> m.OnboardingStartResult:
        return cast(m.OnboardingStartResult, await self._invoke('onboarding.start', params, timeout))

    async def state(self, params: m.OnboardingStateParams, *, timeout: float = 30) -> m.OnboardingRunStateResult:
        return cast(m.OnboardingRunStateResult, await self._invoke('onboarding.state', params, timeout))

class PasteAPI(_Namespace):

    async def collapse(self, params: m.PasteCollapseParams, *, timeout: float = 30) -> m.PasteCollapseResult:
        return cast(m.PasteCollapseResult, await self._invoke('paste.collapse', params, timeout))

class PdfAPI(_Namespace):

    async def attach(self, params: m.PdfAttachParams, *, timeout: float = 30) -> m.PdfAttachResult:
        return cast(m.PdfAttachResult, await self._invoke('pdf.attach', params, timeout))

class PetAPI(_Namespace):

    async def cancel(self, params: m.PetCancelParams, *, timeout: float = 30) -> m.PetCancelResult:
        return cast(m.PetCancelResult, await self._invoke('pet.cancel', params, timeout))

    async def cells(self, params: m.PetCellsParams, *, timeout: float = 30) -> m.PetCellsResult:
        return cast(m.PetCellsResult, await self._invoke('pet.cells', params, timeout))

    async def disable(self, params: m.ProfileParams, *, timeout: float = 30) -> m.OkResult:
        return cast(m.OkResult, await self._invoke('pet.disable', params, timeout))

    async def export(self, params: m.PetSlugParams, *, timeout: float = 30) -> m.PetExportResult:
        return cast(m.PetExportResult, await self._invoke('pet.export', params, timeout))

    async def gallery(self, params: m.PetGalleryParams, *, timeout: float = 30) -> m.PetGalleryResult:
        return cast(m.PetGalleryResult, await self._invoke('pet.gallery', params, timeout))

    async def generate(self, params: m.PetGenerateParams, *, timeout: float = 30) -> m.PetGenerateResult:
        return cast(m.PetGenerateResult, await self._invoke('pet.generate', params, timeout))

    async def generate_status(self, params: m.ProfileParams, *, timeout: float = 30) -> m.PetGenerateStatusResult:
        return cast(m.PetGenerateStatusResult, await self._invoke('pet.generate.status', params, timeout))

    async def hatch(self, params: m.PetHatchParams, *, timeout: float = 30) -> m.PetHatchResult:
        return cast(m.PetHatchResult, await self._invoke('pet.hatch', params, timeout))

    async def info(self, params: m.PetInfoParams, *, timeout: float = 30) -> m.PetInfoResult:
        return cast(m.PetInfoResult, await self._invoke('pet.info', params, timeout))

    async def info_meta(self, params: m.ProfileParams, *, timeout: float = 30) -> m.PetInfoMetaResult:
        return cast(m.PetInfoMetaResult, await self._invoke('pet.info.meta', params, timeout))

    async def remove(self, params: m.PetSlugParams, *, timeout: float = 30) -> m.PetSlugResult:
        return cast(m.PetSlugResult, await self._invoke('pet.remove', params, timeout))

    async def rename(self, params: m.PetRenameParams, *, timeout: float = 30) -> m.PetSlugResult:
        return cast(m.PetSlugResult, await self._invoke('pet.rename', params, timeout))

    async def scale(self, params: m.PetScaleParams, *, timeout: float = 30) -> m.PetScaleResult:
        return cast(m.PetScaleResult, await self._invoke('pet.scale', params, timeout))

    async def select(self, params: m.PetSlugParams, *, timeout: float = 30) -> m.PetSlugResult:
        return cast(m.PetSlugResult, await self._invoke('pet.select', params, timeout))

    async def thumb(self, params: m.PetThumbParams, *, timeout: float = 30) -> m.PetThumbResult:
        return cast(m.PetThumbResult, await self._invoke('pet.thumb', params, timeout))

class PluginsAPI(_Namespace):

    async def catalog_lookup(self, params: m.PluginCatalogLookupParams, *, timeout: float = 30) -> m.PluginCatalogLookupResult:
        return cast(m.PluginCatalogLookupResult, await self._invoke('plugins.catalog.lookup', params, timeout))

    async def list(self, params: m.PluginsListParams, *, timeout: float = 30) -> m.PluginsListResult:
        return cast(m.PluginsListResult, await self._invoke('plugins.list', params, timeout))

    async def manage(self, params: m.PluginsManageParams, *, timeout: float = 30) -> m.PluginsManageResult:
        return cast(m.PluginsManageResult, await self._invoke('plugins.manage', params, timeout))

class PreviewAPI(_Namespace):

    async def restart(self, params: m.PreviewRestartParams, *, timeout: float = 30) -> m.TaskIdResult:
        return cast(m.TaskIdResult, await self._invoke('preview.restart', params, timeout))

class ProcessAPI(_Namespace):

    async def kill(self, params: m.ProcessKillParams, *, timeout: float = 30) -> m.ProcessKillResult:
        return cast(m.ProcessKillResult, await self._invoke('process.kill', params, timeout))

    async def list(self, params: m.ProcessListParams, *, timeout: float = 30) -> m.ProcessListResult:
        return cast(m.ProcessListResult, await self._invoke('process.list', params, timeout))

    async def stop(self, params: m.ProcessStopParams, *, timeout: float = 30) -> m.ProcessStopResult:
        return cast(m.ProcessStopResult, await self._invoke('process.stop', params, timeout))

class ProfilesAPI(_Namespace):

    async def configure(self, params: m.ProfilesConfigureParams, *, timeout: float = 30) -> m.ProfilesConfigureResult:
        return cast(m.ProfilesConfigureResult, await self._invoke('profiles.configure', params, timeout))

    async def create(self, params: m.ProfilesCreateParams, *, timeout: float = 30) -> m.ProfilesCreateResult:
        return cast(m.ProfilesCreateResult, await self._invoke('profiles.create', params, timeout))

    async def describe(self, params: m.ProfileNameParams, *, timeout: float = 30) -> m.ProfilesDescribeResult:
        return cast(m.ProfilesDescribeResult, await self._invoke('profiles.describe', params, timeout))

    async def get_asset(self, params: m.ProfilesGetAssetParams, *, timeout: float = 30) -> m.ProfilesGetAssetResult:
        return cast(m.ProfilesGetAssetResult, await self._invoke('profiles.get_asset', params, timeout))

    @overload
    async def list(self, params: m.ProfilesListParams, *, timeout: float = 30) -> m.ProfilesListResult: ...
    @overload
    async def list(self, params: m.CanonicalProfilesParams, *, timeout: float = 30) -> m.CanonicalProfilesResult: ...
    async def list(self, params: m.ProfilesListParams | m.CanonicalProfilesParams, *, timeout: float = 30) -> m.ProfilesListResult | m.CanonicalProfilesResult:
        return cast(m.ProfilesListResult | m.CanonicalProfilesResult, await self._invoke('profiles.list', params, timeout))

    async def set_asset(self, params: m.ProfilesSetAssetParams, *, timeout: float = 30) -> m.ProfilesSetAssetResult:
        return cast(m.ProfilesSetAssetResult, await self._invoke('profiles.set_asset', params, timeout))

class ProjectAPI(_Namespace):

    async def facts(self, params: m.ProjectFactsParams, *, timeout: float = 30) -> m.ProjectFactsResult:
        return cast(m.ProjectFactsResult, await self._invoke('project.facts', params, timeout))

class ProjectsAPI(_Namespace):

    async def add_folder(self, params: m.ProjectsAddFolderParams, *, timeout: float = 30) -> m.ProjectResult:
        return cast(m.ProjectResult, await self._invoke('projects.add_folder', params, timeout))

    async def archive(self, params: m.ProjectsArchiveParams, *, timeout: float = 30) -> m.ProjectsPayload:
        return cast(m.ProjectsPayload, await self._invoke('projects.archive', params, timeout))

    async def create(self, params: m.ProjectsCreateParams, *, timeout: float = 30) -> m.OptionalProjectResult:
        return cast(m.OptionalProjectResult, await self._invoke('projects.create', params, timeout))

    async def delete(self, params: m.ProjectIdParams, *, timeout: float = 30) -> m.ProjectsPayload:
        return cast(m.ProjectsPayload, await self._invoke('projects.delete', params, timeout))

    async def discover_repos(self, params: m.ProjectsDiscoverReposParams, *, timeout: float = 30) -> m.ProjectsDiscoverReposResult:
        return cast(m.ProjectsDiscoverReposResult, await self._invoke('projects.discover_repos', params, timeout))

    async def for_cwd(self, params: m.ProjectsForCwdParams, *, timeout: float = 30) -> m.ProjectsForCwdResult:
        return cast(m.ProjectsForCwdResult, await self._invoke('projects.for_cwd', params, timeout))

    async def get(self, params: m.ProjectIdParams, *, timeout: float = 30) -> m.ProjectResult:
        return cast(m.ProjectResult, await self._invoke('projects.get', params, timeout))

    async def list(self, params: m.ProfileParams, *, timeout: float = 30) -> m.ProjectsPayload:
        return cast(m.ProjectsPayload, await self._invoke('projects.list', params, timeout))

    async def project_sessions(self, params: m.ProjectsProjectSessionsParams, *, timeout: float = 30) -> m.ProjectsProjectSessionsResult:
        return cast(m.ProjectsProjectSessionsResult, await self._invoke('projects.project_sessions', params, timeout))

    async def record_repos(self, params: m.ProjectsRecordReposParams, *, timeout: float = 30) -> m.ProjectsRecordReposResult:
        return cast(m.ProjectsRecordReposResult, await self._invoke('projects.record_repos', params, timeout))

    async def remove_folder(self, params: m.ProjectFolderParams, *, timeout: float = 30) -> m.ProjectResult:
        return cast(m.ProjectResult, await self._invoke('projects.remove_folder', params, timeout))

    async def set_active(self, params: m.ProjectsSetActiveParams, *, timeout: float = 30) -> m.ActiveIdResult:
        return cast(m.ActiveIdResult, await self._invoke('projects.set_active', params, timeout))

    async def set_primary(self, params: m.ProjectFolderParams, *, timeout: float = 30) -> m.ProjectResult:
        return cast(m.ProjectResult, await self._invoke('projects.set_primary', params, timeout))

    async def tree(self, params: m.ProjectsTreeParams, *, timeout: float = 30) -> m.ProjectsTreeResult:
        return cast(m.ProjectsTreeResult, await self._invoke('projects.tree', params, timeout))

    async def update(self, params: m.ProjectsUpdateParams, *, timeout: float = 30) -> m.ProjectResult:
        return cast(m.ProjectResult, await self._invoke('projects.update', params, timeout))

class PromptAPI(_Namespace):

    async def background(self, params: m.SideAgentParams, *, timeout: float = 30) -> m.TaskIdResult:
        return cast(m.TaskIdResult, await self._invoke('prompt.background', params, timeout))

    async def btw(self, params: m.SideAgentParams, *, timeout: float = 30) -> m.TaskIdResult:
        return cast(m.TaskIdResult, await self._invoke('prompt.btw', params, timeout))

    async def cancel(self, params: m.PromptCancelParams, *, timeout: float = 30) -> m.AdmissionStatus:
        return cast(m.AdmissionStatus, await self._invoke('prompt.cancel', params, timeout))

    async def receipt(self, params: m.PromptReceiptParams, *, timeout: float = 30) -> m.PromptReceiptResult:
        return cast(m.PromptReceiptResult, await self._invoke('prompt.receipt', params, timeout))

    async def replace_queued(self, params: m.CanonicalReplaceQueuedParams, *, timeout: float = 30) -> m.AdmissionStatus:
        return cast(m.AdmissionStatus, await self._invoke('prompt.replace_queued', params, timeout))

    async def resolve_unknown(self, params: m.PromptResolveUnknownParams, *, timeout: float = 30) -> m.AdmissionStatus:
        return cast(m.AdmissionStatus, await self._invoke('prompt.resolve_unknown', params, timeout))

    async def steer_queued(self, params: m.CanonicalSteerQueuedParams, *, timeout: float = 30) -> m.AdmissionStatus:
        return cast(m.AdmissionStatus, await self._invoke('prompt.steer_queued', params, timeout))

    @overload
    async def submit(self, params: m.PromptSubmitParams, *, timeout: float = 30) -> m.PromptSubmitResult: ...
    @overload
    async def submit(self, params: m.CanonicalSubmitParams, *, timeout: float = 30) -> m.CanonicalSubmitResult: ...
    async def submit(self, params: m.PromptSubmitParams | m.CanonicalSubmitParams, *, timeout: float = 30) -> m.PromptSubmitResult | m.CanonicalSubmitResult:
        return cast(m.PromptSubmitResult | m.CanonicalSubmitResult, await self._invoke('prompt.submit', params, timeout))

class ReloadAPI(_Namespace):

    async def env(self, params: m.ReloadEnvParams, *, timeout: float = 30) -> m.ReloadEnvResult:
        return cast(m.ReloadEnvResult, await self._invoke('reload.env', params, timeout))

    async def mcp(self, params: m.ReloadMcpParams, *, timeout: float = 30) -> m.ReloadMcpResult:
        return cast(m.ReloadMcpResult, await self._invoke('reload.mcp', params, timeout))

class RequestAPI(_Namespace):

    async def answer(self, params: m.RequestAnswerParams, *, timeout: float = 30) -> m.RequestAnswerResult:
        return cast(m.RequestAnswerResult, await self._invoke('request.answer', params, timeout))

class RollbackAPI(_Namespace):

    async def diff(self, params: m.RollbackDiffParams, *, timeout: float = 30) -> m.RollbackDiffResult:
        return cast(m.RollbackDiffResult, await self._invoke('rollback.diff', params, timeout))

    async def list(self, params: m.RollbackListParams, *, timeout: float = 30) -> m.RollbackListResult:
        return cast(m.RollbackListResult, await self._invoke('rollback.list', params, timeout))

    async def restore(self, params: m.RollbackRestoreParams, *, timeout: float = 30) -> m.RollbackRestoreResult:
        return cast(m.RollbackRestoreResult, await self._invoke('rollback.restore', params, timeout))

    async def session_diff(self, params: m.RollbackSessionDiffParams, *, timeout: float = 30) -> m.RollbackSessionDiffResult:
        return cast(m.RollbackSessionDiffResult, await self._invoke('rollback.session_diff', params, timeout))

class RuntimeAPI(_Namespace):

    async def describe(self, params: m.RuntimeDescribeParams, *, timeout: float = 30) -> m.RuntimeDescribeResult:
        return cast(m.RuntimeDescribeResult, await self._invoke('runtime.describe', params, timeout))

class SessionAPI(_Namespace):

    async def account_usage(self, params: m.SessionAccountUsageParams, *, timeout: float = 30) -> m.SessionAccountUsage:
        return cast(m.SessionAccountUsage, await self._invoke('session.account_usage', params, timeout))

    async def activate(self, params: m.SessionActivateParams, *, timeout: float = 30) -> m.SessionActivateResult:
        return cast(m.SessionActivateResult, await self._invoke('session.activate', params, timeout))

    async def active_list(self, params: m.SessionActiveListParams, *, timeout: float = 30) -> m.SessionActiveListResult:
        return cast(m.SessionActiveListResult, await self._invoke('session.active_list', params, timeout))

    async def archive(self, params: m.SessionArchiveParams, *, timeout: float = 30) -> m.SessionArchiveResult:
        return cast(m.SessionArchiveResult, await self._invoke('session.archive', params, timeout))

    async def automation(self, params: m.SessionAutomationParams, *, timeout: float = 30) -> m.SessionAutomationResult:
        return cast(m.SessionAutomationResult, await self._invoke('session.automation', params, timeout))

    async def branch(self, params: m.SessionBranchParams, *, timeout: float = 30) -> m.SessionBranchResult:
        return cast(m.SessionBranchResult, await self._invoke('session.branch', params, timeout))

    async def branch_stored(self, params: m.SessionBranchStoredParams, *, timeout: float = 30) -> m.SessionBranchStoredResult:
        return cast(m.SessionBranchStoredResult, await self._invoke('session.branch_stored', params, timeout))

    async def branch_whole(self, params: m.SessionBranchWholeParams, *, timeout: float = 30) -> m.SessionBranchWholeResult:
        return cast(m.SessionBranchWholeResult, await self._invoke('session.branch_whole', params, timeout))

    async def close(self, params: m.SessionCloseParams, *, timeout: float = 30) -> m.SessionCloseResult:
        return cast(m.SessionCloseResult, await self._invoke('session.close', params, timeout))

    async def compress(self, params: m.SessionCompressParams, *, timeout: float = 30) -> m.SessionCompressResult:
        return cast(m.SessionCompressResult, await self._invoke('session.compress', params, timeout))

    async def context_breakdown(self, params: m.SessionContextBreakdownParams, *, timeout: float = 30) -> m.SessionContextBreakdownResult:
        return cast(m.SessionContextBreakdownResult, await self._invoke('session.context_breakdown', params, timeout))

    async def control(self, params: m.SessionControlParams, *, timeout: float = 30) -> m.SessionControlResult:
        return cast(m.SessionControlResult, await self._invoke('session.control', params, timeout))

    async def control_read(self, params: m.SessionControlReadParams, *, timeout: float = 30) -> m.SessionControlReadResult:
        return cast(m.SessionControlReadResult, await self._invoke('session.control.read', params, timeout))

    @overload
    async def create(self, params: m.SessionCreateParams, *, timeout: float = 30) -> m.SessionCreateResult: ...
    @overload
    async def create(self, params: m.CanonicalCreateParams, *, timeout: float = 30) -> m.CanonicalSnapshot: ...
    async def create(self, params: m.SessionCreateParams | m.CanonicalCreateParams, *, timeout: float = 30) -> m.SessionCreateResult | m.CanonicalSnapshot:
        return cast(m.SessionCreateResult | m.CanonicalSnapshot, await self._invoke('session.create', params, timeout))

    async def cwd_set(self, params: m.SessionCwdSetParams, *, timeout: float = 30) -> m.SessionCwdSetResult:
        return cast(m.SessionCwdSetResult, await self._invoke('session.cwd.set', params, timeout))

    async def delete(self, params: m.SessionDeleteParams, *, timeout: float = 30) -> m.SessionDeleteResult:
        return cast(m.SessionDeleteResult, await self._invoke('session.delete', params, timeout))

    async def detach(self, params: m.SessionDetachParams, *, timeout: float = 30) -> m.SessionDetachResult:
        return cast(m.SessionDetachResult, await self._invoke('session.detach', params, timeout))

    @overload
    async def events_since(self, params: m.SessionEventsSinceParams, *, timeout: float = 30) -> m.SessionEventsSinceResult: ...
    @overload
    async def events_since(self, params: m.CanonicalEventsParams, *, timeout: float = 30) -> m.CanonicalEventsResult: ...
    async def events_since(self, params: m.SessionEventsSinceParams | m.CanonicalEventsParams, *, timeout: float = 30) -> m.SessionEventsSinceResult | m.CanonicalEventsResult:
        return cast(m.SessionEventsSinceResult | m.CanonicalEventsResult, await self._invoke('session.events.since', params, timeout))

    async def events_stats(self, params: m.SessionEventsStatsParams, *, timeout: float = 30) -> m.SessionEventsStatsResult:
        return cast(m.SessionEventsStatsResult, await self._invoke('session.events.stats', params, timeout))

    async def export(self, params: m.SessionExportParams, *, timeout: float = 30) -> m.SessionExportResult:
        return cast(m.SessionExportResult, await self._invoke('session.export', params, timeout))

    async def foreign_import(self, params: m.SessionForeignIdParams, *, timeout: float = 30) -> m.SessionForeignImportResult:
        return cast(m.SessionForeignImportResult, await self._invoke('session.foreign.import', params, timeout))

    async def foreign_list(self, params: m.SessionForeignListParams, *, timeout: float = 30) -> m.SessionForeignListResult:
        return cast(m.SessionForeignListResult, await self._invoke('session.foreign.list', params, timeout))

    async def foreign_preview(self, params: m.SessionForeignIdParams, *, timeout: float = 30) -> m.SessionForeignPreviewResult:
        return cast(m.SessionForeignPreviewResult, await self._invoke('session.foreign.preview', params, timeout))

    async def history(self, params: m.SessionHistoryParams, *, timeout: float = 30) -> m.SessionHistoryResult:
        return cast(m.SessionHistoryResult, await self._invoke('session.history', params, timeout))

    async def info(self, params: m.CanonicalSessionInfoParams, *, timeout: float = 30) -> m.CanonicalSessionInfo:
        return cast(m.CanonicalSessionInfo, await self._invoke('session.info', params, timeout))

    @overload
    async def interrupt(self, params: m.SessionInterruptParams, *, timeout: float = 30) -> m.SessionInterruptResult: ...
    @overload
    async def interrupt(self, params: m.CanonicalControlParams, *, timeout: float = 30) -> m.CanonicalSessionHandle: ...
    async def interrupt(self, params: m.SessionInterruptParams | m.CanonicalControlParams, *, timeout: float = 30) -> m.SessionInterruptResult | m.CanonicalSessionHandle:
        return cast(m.SessionInterruptResult | m.CanonicalSessionHandle, await self._invoke('session.interrupt', params, timeout))

    @overload
    async def list(self, params: m.SessionListParams, *, timeout: float = 30) -> m.SessionListResult: ...
    @overload
    async def list(self, params: m.CanonicalListParams, *, timeout: float = 30) -> m.CanonicalListResult: ...
    async def list(self, params: m.SessionListParams | m.CanonicalListParams, *, timeout: float = 30) -> m.SessionListResult | m.CanonicalListResult:
        return cast(m.SessionListResult | m.CanonicalListResult, await self._invoke('session.list', params, timeout))

    async def most_recent(self, params: m.SessionMostRecentParams, *, timeout: float = 30) -> m.SessionMostRecentResult:
        return cast(m.SessionMostRecentResult, await self._invoke('session.most_recent', params, timeout))

    async def mutate(self, params: m.SessionMutateParams, *, timeout: float = 30) -> m.SessionMutateResult:
        return cast(m.SessionMutateResult, await self._invoke('session.mutate', params, timeout))

    async def prune(self, params: m.SessionPruneParams, *, timeout: float = 30) -> m.SessionPruneResult:
        return cast(m.SessionPruneResult, await self._invoke('session.prune', params, timeout))

    @overload
    async def redirect(self, params: m.SessionCorrectionParams, *, timeout: float = 30) -> m.SessionCorrectionResult: ...
    @overload
    async def redirect(self, params: m.CanonicalCorrectionParams, *, timeout: float = 30) -> m.CanonicalCorrectionResult: ...
    async def redirect(self, params: m.SessionCorrectionParams | m.CanonicalCorrectionParams, *, timeout: float = 30) -> m.SessionCorrectionResult | m.CanonicalCorrectionResult:
        return cast(m.SessionCorrectionResult | m.CanonicalCorrectionResult, await self._invoke('session.redirect', params, timeout))

    @overload
    async def resume(self, params: m.SessionResumeParams, *, timeout: float = 30) -> m.SessionResumeResult: ...
    @overload
    async def resume(self, params: m.CanonicalResumeParams, *, timeout: float = 30) -> m.CanonicalSnapshot: ...
    async def resume(self, params: m.SessionResumeParams | m.CanonicalResumeParams, *, timeout: float = 30) -> m.SessionResumeResult | m.CanonicalSnapshot:
        return cast(m.SessionResumeResult | m.CanonicalSnapshot, await self._invoke('session.resume', params, timeout))

    async def save(self, params: m.SessionSaveParams, *, timeout: float = 30) -> m.SessionSaveResult:
        return cast(m.SessionSaveResult, await self._invoke('session.save', params, timeout))

    async def set_hidden(self, params: m.SessionSetHiddenParams, *, timeout: float = 30) -> m.SessionSetHiddenResult:
        return cast(m.SessionSetHiddenResult, await self._invoke('session.set_hidden', params, timeout))

    async def stats(self, params: m.SessionStatsParams, *, timeout: float = 30) -> m.SessionStats:
        return cast(m.SessionStats, await self._invoke('session.stats', params, timeout))

    async def status(self, params: m.SessionStatusParams, *, timeout: float = 30) -> m.SessionStatusResult:
        return cast(m.SessionStatusResult, await self._invoke('session.status', params, timeout))

    @overload
    async def steer(self, params: m.SessionCorrectionParams, *, timeout: float = 30) -> m.SessionCorrectionResult: ...
    @overload
    async def steer(self, params: m.CanonicalCorrectionParams, *, timeout: float = 30) -> m.CanonicalCorrectionResult: ...
    async def steer(self, params: m.SessionCorrectionParams | m.CanonicalCorrectionParams, *, timeout: float = 30) -> m.SessionCorrectionResult | m.CanonicalCorrectionResult:
        return cast(m.SessionCorrectionResult | m.CanonicalCorrectionResult, await self._invoke('session.steer', params, timeout))

    async def title(self, params: m.SessionTitleParams, *, timeout: float = 30) -> m.SessionTitleResult:
        return cast(m.SessionTitleResult, await self._invoke('session.title', params, timeout))

    async def transcript(self, params: m.StoredTranscriptParams, *, timeout: float = 30) -> m.StoredTranscriptResult:
        return cast(m.StoredTranscriptResult, await self._invoke('session.transcript', params, timeout))

    async def undo(self, params: m.SessionUndoParams, *, timeout: float = 30) -> m.SessionUndoResult:
        return cast(m.SessionUndoResult, await self._invoke('session.undo', params, timeout))

    async def usage(self, params: m.SessionUsageParams, *, timeout: float = 30) -> m.SessionUsageResult:
        return cast(m.SessionUsageResult, await self._invoke('session.usage', params, timeout))

    async def workspace_move(self, params: m.SessionWorkspaceMoveParams, *, timeout: float = 30) -> m.SessionWorkspaceMoveResult:
        return cast(m.SessionWorkspaceMoveResult, await self._invoke('session.workspace.move', params, timeout))

class SetupAPI(_Namespace):

    async def runtime_check(self, params: m.SetupRuntimeCheckParams, *, timeout: float = 30) -> m.SetupRuntimeCheckResult:
        return cast(m.SetupRuntimeCheckResult, await self._invoke('setup.runtime_check', params, timeout))

    async def status(self, params: m.ProfileParams, *, timeout: float = 30) -> m.SetupStatusResult:
        return cast(m.SetupStatusResult, await self._invoke('setup.status', params, timeout))

class SharedMetricsAPI(_Namespace):

    async def desktop_daily(self, params: m.SharedMetricsDesktopDailyParams, *, timeout: float = 30) -> m.SharedMetricsDesktopDailyResult:
        return cast(m.SharedMetricsDesktopDailyResult, await self._invoke('shared_metrics.desktop_daily', params, timeout))

    async def desktop_dislike(self, params: m.SharedMetricsDesktopDislikeParams, *, timeout: float = 30) -> m.OkResult:
        return cast(m.OkResult, await self._invoke('shared_metrics.desktop_dislike', params, timeout))

    async def desktop_feature_use(self, params: m.SharedMetricsDesktopFeatureUseParams, *, timeout: float = 30) -> m.OkResult:
        return cast(m.OkResult, await self._invoke('shared_metrics.desktop_feature_use', params, timeout))

    async def desktop_friction(self, params: m.SharedMetricsDesktopFrictionParams, *, timeout: float = 30) -> m.OkResult:
        return cast(m.OkResult, await self._invoke('shared_metrics.desktop_friction', params, timeout))

    async def desktop_long_frames(self, params: m.SharedMetricsDesktopLongFramesParams, *, timeout: float = 30) -> m.SharedMetricsDesktopDailyResult:
        return cast(m.SharedMetricsDesktopDailyResult, await self._invoke('shared_metrics.desktop_long_frames', params, timeout))

    async def desktop_onboarding(self, params: m.SharedMetricsDesktopOnboardingParams, *, timeout: float = 30) -> m.OkResult:
        return cast(m.OkResult, await self._invoke('shared_metrics.desktop_onboarding', params, timeout))

    async def set(self, params: m.SharedMetricsSetParams, *, timeout: float = 30) -> m.SharedMetricsConsentResult:
        return cast(m.SharedMetricsConsentResult, await self._invoke('shared_metrics.set', params, timeout))

    async def slash_command(self, params: m.SharedMetricsSlashCommandParams, *, timeout: float = 30) -> m.SharedMetricsSlashCommandResult:
        return cast(m.SharedMetricsSlashCommandResult, await self._invoke('shared_metrics.slash_command', params, timeout))

    async def startup_latency(self, params: m.SharedMetricsStartupLatencyParams, *, timeout: float = 30) -> m.SharedMetricsStartupLatencyResult:
        return cast(m.SharedMetricsStartupLatencyResult, await self._invoke('shared_metrics.startup_latency', params, timeout))

    async def status(self, params: m.ProfileParams, *, timeout: float = 30) -> m.SharedMetricsConsentResult:
        return cast(m.SharedMetricsConsentResult, await self._invoke('shared_metrics.status', params, timeout))

    async def update_run(self, params: m.SharedMetricsUpdateRunParams, *, timeout: float = 30) -> m.SharedMetricsUpdateRunResult:
        return cast(m.SharedMetricsUpdateRunResult, await self._invoke('shared_metrics.update_run', params, timeout))

class ShellAPI(_Namespace):

    async def exec(self, params: m.ShellExecParams | m.CanonicalShellExecParams, *, timeout: float = 30) -> m.ShellExecResult:
        return cast(m.ShellExecResult, await self._invoke('shell.exec', params, timeout))

class SkillsAPI(_Namespace):

    async def manage(self, params: m.SkillsManageParams, *, timeout: float = 30) -> m.SkillsManageResult:
        return cast(m.SkillsManageResult, await self._invoke('skills.manage', params, timeout))

    async def reload(self, params: m.SkillsReloadParams, *, timeout: float = 30) -> m.SkillsReloadResult:
        return cast(m.SkillsReloadResult, await self._invoke('skills.reload', params, timeout))

class SlashAPI(_Namespace):

    async def exec(self, params: m.SlashExecParams, *, timeout: float = 30) -> m.SlashExecResult:
        return cast(m.SlashExecResult, await self._invoke('slash.exec', params, timeout))

class SpawnTreeAPI(_Namespace):

    async def list(self, params: m.SpawnTreeListParams, *, timeout: float = 30) -> m.SpawnTreeListResult:
        return cast(m.SpawnTreeListResult, await self._invoke('spawn_tree.list', params, timeout))

    async def load(self, params: m.SpawnTreeLoadParams, *, timeout: float = 30) -> m.SpawnTreeLoadResult:
        return cast(m.SpawnTreeLoadResult, await self._invoke('spawn_tree.load', params, timeout))

    async def save(self, params: m.SpawnTreeSaveParams, *, timeout: float = 30) -> m.SpawnTreeSaveResult:
        return cast(m.SpawnTreeSaveResult, await self._invoke('spawn_tree.save', params, timeout))

class SubagentAPI(_Namespace):

    async def interrupt(self, params: m.SubagentIdParams, *, timeout: float = 30) -> m.SubagentInterruptResult:
        return cast(m.SubagentInterruptResult, await self._invoke('subagent.interrupt', params, timeout))

    async def list(self, params: m.SessionParams, *, timeout: float = 30) -> m.SubagentListResult:
        return cast(m.SubagentListResult, await self._invoke('subagent.list', params, timeout))

    async def roster(self, params: m.ProfileParams, *, timeout: float = 30) -> m.SubagentRosterResult:
        return cast(m.SubagentRosterResult, await self._invoke('subagent.roster', params, timeout))

    async def steer(self, params: m.SubagentSteerParams, *, timeout: float = 30) -> m.SubagentSteerResult:
        return cast(m.SubagentSteerResult, await self._invoke('subagent.steer', params, timeout))

    async def tail(self, params: m.SubagentIdParams, *, timeout: float = 30) -> m.SubagentTailResult:
        return cast(m.SubagentTailResult, await self._invoke('subagent.tail', params, timeout))

class SubscriptionAPI(_Namespace):

    async def change(self, params: m.SubscriptionChangeParams, *, timeout: float = 30) -> m.BillingPendingChangeResult:
        return cast(m.BillingPendingChangeResult, await self._invoke('subscription.change', params, timeout))

    async def preview(self, params: m.SubscriptionPreviewParams, *, timeout: float = 30) -> m.SubscriptionPreviewResult:
        return cast(m.SubscriptionPreviewResult, await self._invoke('subscription.preview', params, timeout))

    async def resume(self, params: m.ProfileParams, *, timeout: float = 30) -> m.BillingPendingChangeResult:
        return cast(m.BillingPendingChangeResult, await self._invoke('subscription.resume', params, timeout))

    async def state(self, params: m.ProfileParams, *, timeout: float = 30) -> m.SubscriptionStateResult:
        return cast(m.SubscriptionStateResult, await self._invoke('subscription.state', params, timeout))

    async def upgrade(self, params: m.SubscriptionUpgradeParams, *, timeout: float = 30) -> m.SubscriptionUpgradeResult:
        return cast(m.SubscriptionUpgradeResult, await self._invoke('subscription.upgrade', params, timeout))

class SystemAPI(_Namespace):

    async def battery(self, params: m.SystemBatteryParams, *, timeout: float = 30) -> m.SystemBatteryResult:
        return cast(m.SystemBatteryResult, await self._invoke('system.battery', params, timeout))

class TerminalAPI(_Namespace):

    async def resize(self, params: m.TerminalResizeParams, *, timeout: float = 30) -> m.TerminalResizeResult:
        return cast(m.TerminalResizeResult, await self._invoke('terminal.resize', params, timeout))

class ToolsAPI(_Namespace):

    async def configure(self, params: m.ToolsConfigureParams, *, timeout: float = 30) -> m.ToolsConfigureResult:
        return cast(m.ToolsConfigureResult, await self._invoke('tools.configure', params, timeout))

    async def list(self, params: m.FieldSessionScoped, *, timeout: float = 30) -> m.ToolsetsListResult:
        return cast(m.ToolsetsListResult, await self._invoke('tools.list', params, timeout))

    async def show(self, params: m.FieldSessionScoped, *, timeout: float = 30) -> m.ToolsShowResult:
        return cast(m.ToolsShowResult, await self._invoke('tools.show', params, timeout))

class ToolsetsAPI(_Namespace):

    async def list(self, params: m.FieldSessionScoped, *, timeout: float = 30) -> m.ToolsetsListResult:
        return cast(m.ToolsetsListResult, await self._invoke('toolsets.list', params, timeout))

class UsageAPI(_Namespace):

    async def bars(self, params: m.ProfileParams, *, timeout: float = 30) -> m.UsageModel:
        return cast(m.UsageModel, await self._invoke('usage.bars', params, timeout))

class VaultAPI(_Namespace):

    async def add(self, params: m.VaultAddParams, *, timeout: float = 30) -> m.VaultAddResult:
        return cast(m.VaultAddResult, await self._invoke('vault.add', params, timeout))

    async def list(self, params: m.ProfileParams, *, timeout: float = 30) -> m.VaultListResult:
        return cast(m.VaultListResult, await self._invoke('vault.list', params, timeout))

    async def lock(self, params: m.VaultLockParams, *, timeout: float = 30) -> m.VaultLockResult:
        return cast(m.VaultLockResult, await self._invoke('vault.lock', params, timeout))

    async def preview_fill(self, params: m.VaultPreviewFillParams, *, timeout: float = 30) -> m.VaultPreviewFillResult:
        return cast(m.VaultPreviewFillResult, await self._invoke('vault.preview.fill', params, timeout))

    async def remove(self, params: m.VaultRemoveParams, *, timeout: float = 30) -> m.VaultRemoveResult:
        return cast(m.VaultRemoveResult, await self._invoke('vault.remove', params, timeout))

    async def source_set(self, params: m.VaultSourceSetParams, *, timeout: float = 30) -> m.VaultSourceSetResult:
        return cast(m.VaultSourceSetResult, await self._invoke('vault.source.set', params, timeout))

    async def sources(self, params: m.ProfileParams, *, timeout: float = 30) -> m.VaultSourcesResult:
        return cast(m.VaultSourcesResult, await self._invoke('vault.sources', params, timeout))

    async def unlock(self, params: m.VaultUnlockParams, *, timeout: float = 30) -> m.VaultUnlockResult:
        return cast(m.VaultUnlockResult, await self._invoke('vault.unlock', params, timeout))

class VerificationAPI(_Namespace):

    async def status(self, params: m.VerificationStatusParams, *, timeout: float = 30) -> m.VerificationStatusResult:
        return cast(m.VerificationStatusResult, await self._invoke('verification.status', params, timeout))

class VoiceAPI(_Namespace):

    async def record(self, params: m.VoiceRecordParams, *, timeout: float = 30) -> m.VoiceRecordResult:
        return cast(m.VoiceRecordResult, await self._invoke('voice.record', params, timeout))

    async def toggle(self, params: m.VoiceToggleParams, *, timeout: float = 30) -> m.VoiceToggleResult:
        return cast(m.VoiceToggleResult, await self._invoke('voice.toggle', params, timeout))

    async def tts(self, params: m.VoiceTtsParams, *, timeout: float = 30) -> m.VoiceTtsResult:
        return cast(m.VoiceTtsResult, await self._invoke('voice.tts', params, timeout))

class WakeAPI(_Namespace):

    async def feed(self, params: m.WakeFeedParams, *, timeout: float = 30) -> m.WakeFeedResult:
        return cast(m.WakeFeedResult, await self._invoke('wake.feed', params, timeout))

    async def pause(self, params: m.WakeControlParams, *, timeout: float = 30) -> m.WakePauseResult:
        return cast(m.WakePauseResult, await self._invoke('wake.pause', params, timeout))

    async def resume(self, params: m.WakeControlParams, *, timeout: float = 30) -> m.WakeResumeResult:
        return cast(m.WakeResumeResult, await self._invoke('wake.resume', params, timeout))

    async def start(self, params: m.WakeStartParams, *, timeout: float = 30) -> m.WakeStartResult:
        return cast(m.WakeStartResult, await self._invoke('wake.start', params, timeout))

    async def status(self, params: m.WakeStatusParams, *, timeout: float = 30) -> m.WakeStatusResult:
        return cast(m.WakeStatusResult, await self._invoke('wake.status', params, timeout))

    async def stop(self, params: m.WakeStopParams, *, timeout: float = 30) -> m.WakeStopResult:
        return cast(m.WakeStopResult, await self._invoke('wake.stop', params, timeout))

class WorkerAPI(_Namespace):

    async def adopt(self, params: m.WorkerScopeParams, *, timeout: float = 30) -> m.WorkerExecution:
        return cast(m.WorkerExecution, await self._invoke('worker.adopt', params, timeout))

    async def persist(self, params: m.WorkerPersistParams, *, timeout: float = 30) -> m.WorkerPersistResult:
        return cast(m.WorkerPersistResult, await self._invoke('worker.persist', params, timeout))

    async def register(self, params: m.WorkerRegisterParams, *, timeout: float = 30) -> m.WorkerExecution:
        return cast(m.WorkerExecution, await self._invoke('worker.register', params, timeout))

class GatewayFacade(_Namespace):
    def __init__(self, invoke: Invoke) -> None:
        super().__init__(invoke)
        self.a2a = A2aAPI(invoke)
        self.agents = AgentsAPI(invoke)
        self.approval = ApprovalAPI(invoke)
        self.billing = BillingAPI(invoke)
        self.bot_delivery = BotDeliveryAPI(invoke)
        self.bot_relay = BotRelayAPI(invoke)
        self.browser = BrowserAPI(invoke)
        self.clarify = ClarifyAPI(invoke)
        self.cli = CliAPI(invoke)
        self.client = ClientAPI(invoke)
        self.clipboard = ClipboardAPI(invoke)
        self.command = CommandAPI(invoke)
        self.commands = CommandsAPI(invoke)
        self.complete = CompleteAPI(invoke)
        self.config = ConfigAPI(invoke)
        self.connection = ConnectionAPI(invoke)
        self.connectors = ConnectorsAPI(invoke)
        self.cron = CronAPI(invoke)
        self.delegation = DelegationAPI(invoke)
        self.diagnostics = DiagnosticsAPI(invoke)
        self.display = DisplayAPI(invoke)
        self.file = FileAPI(invoke)
        self.free_tier = FreeTierAPI(invoke)
        self.gateway = GatewayAPI(invoke)
        self.groups = GroupsAPI(invoke)
        self.handoff = HandoffAPI(invoke)
        self.i18n = I18nAPI(invoke)
        self.image = ImageAPI(invoke)
        self.input = InputAPI(invoke)
        self.insights = InsightsAPI(invoke)
        self.kanban = KanbanAPI(invoke)
        self.learning = LearningAPI(invoke)
        self.llm = LlmAPI(invoke)
        self.machine = MachineAPI(invoke)
        self.mcp = McpAPI(invoke)
        self.message = MessageAPI(invoke)
        self.model = ModelAPI(invoke)
        self.onboarding = OnboardingAPI(invoke)
        self.paste = PasteAPI(invoke)
        self.pdf = PdfAPI(invoke)
        self.pet = PetAPI(invoke)
        self.plugins = PluginsAPI(invoke)
        self.preview = PreviewAPI(invoke)
        self.process = ProcessAPI(invoke)
        self.profiles = ProfilesAPI(invoke)
        self.project = ProjectAPI(invoke)
        self.projects = ProjectsAPI(invoke)
        self.prompt = PromptAPI(invoke)
        self.reload = ReloadAPI(invoke)
        self.request = RequestAPI(invoke)
        self.rollback = RollbackAPI(invoke)
        self.runtime = RuntimeAPI(invoke)
        self.session = SessionAPI(invoke)
        self.setup = SetupAPI(invoke)
        self.shared_metrics = SharedMetricsAPI(invoke)
        self.shell = ShellAPI(invoke)
        self.skills = SkillsAPI(invoke)
        self.slash = SlashAPI(invoke)
        self.spawn_tree = SpawnTreeAPI(invoke)
        self.subagent = SubagentAPI(invoke)
        self.subscription = SubscriptionAPI(invoke)
        self.system = SystemAPI(invoke)
        self.terminal = TerminalAPI(invoke)
        self.tools = ToolsAPI(invoke)
        self.toolsets = ToolsetsAPI(invoke)
        self.usage = UsageAPI(invoke)
        self.vault = VaultAPI(invoke)
        self.verification = VerificationAPI(invoke)
        self.voice = VoiceAPI(invoke)
        self.wake = WakeAPI(invoke)
        self.worker = WorkerAPI(invoke)

    async def ping(self, params: m.PingParams, *, timeout: float = 30) -> m.PingResult:
        return cast(m.PingResult, await self._invoke('ping', params, timeout))
