# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    CanonicalGroupsPeerInviteParams,
    CanonicalGroupsPeerRegisterParams,
    CanonicalGroupsPeerRevokeParams,
    CanonicalRoomApproveParams,
    CanonicalRoomAttemptParams,
    CanonicalRoomCreateParams,
    GroupsApproveParams,
    GroupsApproveResult,
    GroupsAttachmentDownloadParams,
    GroupsAttachmentUploadParams,
    GroupsCapabilitiesParams,
    GroupsCapabilitiesResult,
    GroupsContextParams,
    GroupsContextResult,
    GroupsContinueParams,
    GroupsContinueResult,
    GroupsCreateParams,
    GroupsCreateResult,
    GroupsDemoteParams,
    GroupsDemoteResult,
    GroupsDisbandParams,
    GroupsDisbandResult,
    GroupsDiscardParams,
    GroupsDiscardResult,
    GroupsListParams,
    GroupsListResult,
    GroupsLogParams,
    GroupsLogResult,
    GroupsPeerInviteParams,
    GroupsPeerInviteResult,
    GroupsPeerRegisterParams,
    GroupsPeerRegisterResult,
    GroupsPeerRevokeParams,
    GroupsPeerRevokeResult,
    GroupsPromoteParams,
    GroupsPromoteResult,
    GroupsRenameParams,
    GroupsRenameResult,
    GroupsReplicaStateParams,
    GroupsReplicaStateResult,
    GroupsReplicateParams,
    GroupsReplicateResult,
    GroupsRetryParams,
    GroupsRetryResult,
    GroupsSendParams,
    GroupsSendResult,
    GroupsStateParams,
    GroupsStateResult,
    GroupsStopParams,
    GroupsStopResult,
    RoomAttachment,
    RoomAttachmentBytes,
)
from hermes_gateway_client.rpc import RpcNamespace


class GroupsAPI(RpcNamespace):
    async def approve(
        self,
        params: GroupsApproveParams | CanonicalRoomApproveParams,
        *,
        timeout: float = 30,
    ) -> GroupsApproveResult:
        """Resolve one exact pending approval raised by a local or peer room
        member."""
        return await self._call(
            "groups.approve", params, GroupsApproveResult, timeout=timeout
        )

    async def attachment_download(
        self, params: GroupsAttachmentDownloadParams, *, timeout: float = 30
    ) -> RoomAttachmentBytes:
        """Read one committed attachment for a live room viewer."""
        return await self._call(
            "groups.attachment.download", params, RoomAttachmentBytes, timeout=timeout
        )

    async def attachment_upload(
        self, params: GroupsAttachmentUploadParams, *, timeout: float = 30
    ) -> RoomAttachment:
        """Store one attachment for a later groups.send manifest (idempotent per
        upload_id)."""
        return await self._call(
            "groups.attachment.upload", params, RoomAttachment, timeout=timeout
        )

    async def capabilities(
        self, params: GroupsCapabilitiesParams | None = None, *, timeout: float = 30
    ) -> GroupsCapabilitiesResult:
        """Describe the hosted-room protocol implemented by this gateway."""
        return await self._call(
            "groups.capabilities", params, GroupsCapabilitiesResult, timeout=timeout
        )

    async def context(
        self, params: GroupsContextParams, *, timeout: float = 30
    ) -> GroupsContextResult:
        """Set one hosted room's purpose and shared notes; members see them from
        the next message."""
        return await self._call(
            "groups.context", params, GroupsContextResult, timeout=timeout
        )

    async def continue_(
        self, params: GroupsContinueParams, *, timeout: float = 30
    ) -> GroupsContinueResult:
        """Grant a discussion paused at its cap (room.activity bounded) one more
        budget; writes room.continued."""
        return await self._call(
            "groups.continue", params, GroupsContinueResult, timeout=timeout
        )

    async def create(
        self,
        params: GroupsCreateParams | CanonicalRoomCreateParams,
        *,
        timeout: float = 30,
    ) -> GroupsCreateResult:
        """Create a hosted room idempotently; authority is this gateway's stable
        install identity."""
        return await self._call(
            "groups.create", params, GroupsCreateResult, timeout=timeout
        )

    async def demote(
        self, params: GroupsDemoteParams, *, timeout: float = 30
    ) -> GroupsDemoteResult:
        """Fence this gateway's stale room authority against a proven newer epoch."""
        return await self._call(
            "groups.demote", params, GroupsDemoteResult, timeout=timeout
        )

    async def disband(
        self, params: GroupsDisbandParams, *, timeout: float = 30
    ) -> GroupsDisbandResult:
        """Permanently tombstone a hosted room id after stopping its work and
        revoking peer routes."""
        return await self._call(
            "groups.disband", params, GroupsDisbandResult, timeout=timeout
        )

    async def discard(
        self, params: GroupsDiscardParams, *, timeout: float = 30
    ) -> GroupsDiscardResult:
        """Discard one indeterminate room task after explicit user confirmation."""
        return await self._call(
            "groups.discard", params, GroupsDiscardResult, timeout=timeout
        )

    async def list(
        self, params: GroupsListParams | None = None, *, timeout: float = 30
    ) -> GroupsListResult:
        """List rooms hosted by this gateway, most recently changed first."""
        return await self._call(
            "groups.list", params, GroupsListResult, timeout=timeout
        )

    async def log(
        self, params: GroupsLogParams, *, timeout: float = 30
    ) -> GroupsLogResult:
        """A monotonic room-log delta after since_seq, bounded by count and page
        bytes."""
        return await self._call("groups.log", params, GroupsLogResult, timeout=timeout)

    async def peer_invite(
        self,
        params: GroupsPeerInviteParams | CanonicalGroupsPeerInviteParams,
        *,
        timeout: float = 30,
    ) -> GroupsPeerInviteResult:
        """Mint one target-issued room/profile grant for a prospective room home."""
        return await self._call(
            "groups.peer.invite", params, GroupsPeerInviteResult, timeout=timeout
        )

    async def peer_register(
        self,
        params: GroupsPeerRegisterParams | CanonicalGroupsPeerRegisterParams,
        *,
        timeout: float = 30,
    ) -> GroupsPeerRegisterResult:
        """Register and probe one scoped peer route on the room home."""
        return await self._call(
            "groups.peer.register", params, GroupsPeerRegisterResult, timeout=timeout
        )

    async def peer_revoke(
        self,
        params: GroupsPeerRevokeParams | CanonicalGroupsPeerRevokeParams,
        *,
        timeout: float = 30,
    ) -> GroupsPeerRevokeResult:
        """Revoke one target-issued grant using its exact profile scope."""
        return await self._call(
            "groups.peer.revoke", params, GroupsPeerRevokeResult, timeout=timeout
        )

    async def promote(
        self, params: GroupsPromoteParams, *, timeout: float = 30
    ) -> GroupsPromoteResult:
        """Continue a replicated room on this gateway at epoch + 1; requires
        confirm=true."""
        return await self._call(
            "groups.promote", params, GroupsPromoteResult, timeout=timeout
        )

    async def rename(
        self, params: GroupsRenameParams, *, timeout: float = 30
    ) -> GroupsRenameResult:
        """Rename one hosted room atomically with its replay event."""
        return await self._call(
            "groups.rename", params, GroupsRenameResult, timeout=timeout
        )

    async def replica_state(
        self, params: GroupsReplicaStateParams, *, timeout: float = 30
    ) -> GroupsReplicaStateResult:
        """The local replica's coverage and authority lineage for one room."""
        return await self._call(
            "groups.replica_state", params, GroupsReplicaStateResult, timeout=timeout
        )

    async def replicate(
        self, params: GroupsReplicateParams, *, timeout: float = 30
    ) -> GroupsReplicateResult:
        """Persist one authority-stamped replay page into the local replica store;
        idempotent."""
        return await self._call(
            "groups.replicate", params, GroupsReplicateResult, timeout=timeout
        )

    async def retry(
        self,
        params: GroupsRetryParams | CanonicalRoomAttemptParams,
        *,
        timeout: float = 30,
    ) -> GroupsRetryResult:
        """Retry one indeterminate room task after explicit user confirmation."""
        return await self._call(
            "groups.retry", params, GroupsRetryResult, timeout=timeout
        )

    async def send(
        self, params: GroupsSendParams, *, timeout: float = 30
    ) -> GroupsSendResult:
        """Append one inert message.user event idempotently; the actor is server-
        owned."""
        return await self._call(
            "groups.send", params, GroupsSendResult, timeout=timeout
        )

    async def state(
        self, params: GroupsStateParams, *, timeout: float = 30
    ) -> GroupsStateResult:
        """One hosted room's replay cursor and fenced authority state, plus live
        driver status."""
        return await self._call(
            "groups.state", params, GroupsStateResult, timeout=timeout
        )

    async def stop(
        self, params: GroupsStopParams, *, timeout: float = 30
    ) -> GroupsStopResult:
        """Durably cancel queued or running work for one hosted room."""
        return await self._call(
            "groups.stop", params, GroupsStopResult, timeout=timeout
        )
