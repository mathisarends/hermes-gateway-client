# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

import builtins
from enum import StrEnum
from typing import Any, Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    GroupsApproveResult,
    GroupsAttachmentDownloadParams,
    GroupsAttachmentUploadParams,
    GroupsCapabilitiesParams,
    GroupsCapabilitiesResult,
    GroupsContextParams,
    GroupsContextResult,
    GroupsContinueParams,
    GroupsContinueResult,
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
    GroupsPeerInviteResult,
    GroupsPeerRegisterResult,
    GroupsPeerRevokeResult,
    GroupsPromoteParams,
    GroupsPromoteResult,
    GroupsRenameParams,
    GroupsRenameResult,
    GroupsReplicaStateParams,
    GroupsReplicaStateResult,
    GroupsReplicateParams,
    GroupsReplicateResult,
    GroupsRetryResult,
    GroupsSendParams,
    GroupsSendResult,
    GroupsStateParams,
    GroupsStateResult,
    GroupsStopParams,
    GroupsStopResult,
    RoomAttachment,
    RoomAttachmentBytes,
    RoomMemberInput,
)


class GroupsCommand(StrEnum):
    APPROVE = "groups.approve"
    ATTACHMENT_DOWNLOAD = "groups.attachment.download"
    ATTACHMENT_UPLOAD = "groups.attachment.upload"
    CAPABILITIES = "groups.capabilities"
    CONTEXT = "groups.context"
    CONTINUE_ = "groups.continue"
    CREATE = "groups.create"
    DEMOTE = "groups.demote"
    DISBAND = "groups.disband"
    DISCARD = "groups.discard"
    LIST = "groups.list"
    LOG = "groups.log"
    PEER_INVITE = "groups.peer.invite"
    PEER_REGISTER = "groups.peer.register"
    PEER_REVOKE = "groups.peer.revoke"
    PROMOTE = "groups.promote"
    RENAME = "groups.rename"
    REPLICA_STATE = "groups.replica_state"
    REPLICATE = "groups.replicate"
    RETRY = "groups.retry"
    SEND = "groups.send"
    STATE = "groups.state"
    STOP = "groups.stop"


class GroupsApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def approve(
        self,
        *,
        room_id: str,
        member_id: str,
        task_id: str,
        execution_generation: int,
        choice: Literal["once", "session", "always", "deny"] | Literal["once", "deny"],
        request_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsApproveResult:
        """Resolve one exact pending approval raised by a local or peer room
        member."""
        params_type = self._executor.params_type(GroupsCommand.APPROVE)
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.APPROVE,
            params=params_type.from_fields(
                room_id=room_id,
                member_id=member_id,
                task_id=task_id,
                execution_generation=execution_generation,
                choice=choice,
                request_id=request_id,
                profile=profile,
            ),
            timeout=timeout,
        )
        return decode_result(GroupsApproveResult, rpc_reply)

    async def attachment_download(
        self,
        *,
        room_id: str,
        event_id: str,
        attachment_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> RoomAttachmentBytes:
        """Read one committed attachment for a live room viewer."""
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.ATTACHMENT_DOWNLOAD,
            params=GroupsAttachmentDownloadParams.from_fields(
                room_id=room_id,
                event_id=event_id,
                attachment_id=attachment_id,
                profile=profile,
            ),
            timeout=timeout,
        )
        return decode_result(RoomAttachmentBytes, rpc_reply)

    async def attachment_upload(
        self,
        *,
        room_id: str,
        upload_id: str,
        kind: str,
        name: str,
        mime: str,
        data_base64: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> RoomAttachment:
        """Store one attachment for a later groups.send manifest (idempotent per
        upload_id)."""
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.ATTACHMENT_UPLOAD,
            params=GroupsAttachmentUploadParams.from_fields(
                room_id=room_id,
                upload_id=upload_id,
                kind=kind,
                name=name,
                mime=mime,
                data_base64=data_base64,
                profile=profile,
            ),
            timeout=timeout,
        )
        return decode_result(RoomAttachment, rpc_reply)

    async def capabilities(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> GroupsCapabilitiesResult:
        """Describe the hosted-room protocol implemented by this gateway."""
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.CAPABILITIES,
            params=GroupsCapabilitiesParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(GroupsCapabilitiesResult, rpc_reply)

    async def context(
        self,
        *,
        room_id: str,
        event_id: str,
        purpose: str,
        notes: str,
        profile: str | None | MISSING = MISSING,
        routing: Literal["everyone", "lead", "auto"] | None | MISSING = MISSING,
        lead_member_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsContextResult:
        """Set one hosted room's purpose and shared notes; members see them from
        the next message."""
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.CONTEXT,
            params=GroupsContextParams.from_fields(
                room_id=room_id,
                event_id=event_id,
                purpose=purpose,
                notes=notes,
                profile=profile,
                routing=routing,
                lead_member_id=lead_member_id,
            ),
            timeout=timeout,
        )
        return decode_result(GroupsContextResult, rpc_reply)

    async def continue_(
        self,
        *,
        room_id: str,
        discussion_event_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsContinueResult:
        """Grant a discussion paused at its cap (room.activity bounded) one more
        budget; writes room.continued."""
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.CONTINUE_,
            params=GroupsContinueParams.from_fields(
                room_id=room_id,
                discussion_event_id=discussion_event_id,
                profile=profile,
            ),
            timeout=timeout,
        )
        return decode_result(GroupsContinueResult, rpc_reply)

    async def create(
        self,
        *,
        room_id: str,
        name: str,
        members: builtins.list[RoomMemberInput],
        profile: str | None | MISSING = MISSING,
        authority_gateway_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsCreateResult:
        """Create a hosted room idempotently; authority is this gateway's stable
        install identity."""
        params_type = self._executor.params_type(GroupsCommand.CREATE)
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.CREATE,
            params=params_type.from_fields(
                room_id=room_id,
                name=name,
                members=members,
                profile=profile,
                authority_gateway_id=authority_gateway_id,
            ),
            timeout=timeout,
        )
        return decode_result(GroupsCreateResult, rpc_reply)

    async def demote(
        self,
        *,
        room_id: str,
        observed_gateway_id: str,
        observed_epoch: int,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsDemoteResult:
        """Fence this gateway's stale room authority against a proven newer epoch."""
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.DEMOTE,
            params=GroupsDemoteParams.from_fields(
                room_id=room_id,
                observed_gateway_id=observed_gateway_id,
                observed_epoch=observed_epoch,
                profile=profile,
            ),
            timeout=timeout,
        )
        return decode_result(GroupsDemoteResult, rpc_reply)

    async def disband(
        self,
        *,
        room_id: str,
        profile: str | None | MISSING = MISSING,
        cancel_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsDisbandResult:
        """Permanently tombstone a hosted room id after stopping its work and
        revoking peer routes."""
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.DISBAND,
            params=GroupsDisbandParams.from_fields(
                room_id=room_id, profile=profile, cancel_id=cancel_id
            ),
            timeout=timeout,
        )
        return decode_result(GroupsDisbandResult, rpc_reply)

    async def discard(
        self,
        *,
        room_id: str,
        member_id: str,
        task_id: str,
        execution_generation: int,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsDiscardResult:
        """Discard one indeterminate room task after explicit user confirmation."""
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.DISCARD,
            params=GroupsDiscardParams.from_fields(
                room_id=room_id,
                member_id=member_id,
                task_id=task_id,
                execution_generation=execution_generation,
                profile=profile,
            ),
            timeout=timeout,
        )
        return decode_result(GroupsDiscardResult, rpc_reply)

    async def list(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        include_disbanded: bool | None | MISSING = MISSING,
        limit: int | None | MISSING = MISSING,
        offset: int | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsListResult:
        """List rooms hosted by this gateway, most recently changed first."""
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.LIST,
            params=GroupsListParams.from_fields(
                profile=profile,
                include_disbanded=include_disbanded,
                limit=limit,
                offset=offset,
            ),
            timeout=timeout,
        )
        return decode_result(GroupsListResult, rpc_reply)

    async def log(
        self,
        *,
        room_id: str,
        profile: str | None | MISSING = MISSING,
        since_seq: int | None | MISSING = MISSING,
        limit: int | None | MISSING = MISSING,
        include_disbanded: bool | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsLogResult:
        """A monotonic room-log delta after since_seq, bounded by count and page
        bytes."""
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.LOG,
            params=GroupsLogParams.from_fields(
                room_id=room_id,
                profile=profile,
                since_seq=since_seq,
                limit=limit,
                include_disbanded=include_disbanded,
            ),
            timeout=timeout,
        )
        return decode_result(GroupsLogResult, rpc_reply)

    async def peer_invite(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        room_id: str | None | MISSING = MISSING,
        home_install_id: str | None | MISSING = MISSING,
        authority_gateway_id: str | None | MISSING = MISSING,
        authority_epoch: int | None | MISSING = MISSING,
        member_id: str | None | MISSING = MISSING,
        grant_id: str | None | MISSING = MISSING,
        ttl_seconds: float | None | MISSING = MISSING,
        status_ttl_seconds: float | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsPeerInviteResult:
        """Mint one target-issued room/profile grant for a prospective room home."""
        params_type = self._executor.params_type(GroupsCommand.PEER_INVITE)
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.PEER_INVITE,
            params=params_type.from_fields(
                profile=profile,
                room_id=room_id,
                home_install_id=home_install_id,
                authority_gateway_id=authority_gateway_id,
                authority_epoch=authority_epoch,
                member_id=member_id,
                grant_id=grant_id,
                ttl_seconds=ttl_seconds,
                status_ttl_seconds=status_ttl_seconds,
            ),
            timeout=timeout,
        )
        return decode_result(GroupsPeerInviteResult, rpc_reply)

    async def peer_register(
        self,
        *,
        room_id: str,
        member_id: str,
        target_url: str,
        target_profile: str,
        grant: str,
        catalog: dict[str, Any],
        profile: str | None | MISSING = MISSING,
        cancellation_scope_id: str | None | MISSING = MISSING,
        trace_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsPeerRegisterResult:
        """Register and probe one scoped peer route on the room home."""
        params_type = self._executor.params_type(GroupsCommand.PEER_REGISTER)
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.PEER_REGISTER,
            params=params_type.from_fields(
                room_id=room_id,
                member_id=member_id,
                target_url=target_url,
                target_profile=target_profile,
                grant=grant,
                catalog=catalog,
                profile=profile,
                cancellation_scope_id=cancellation_scope_id,
                trace_id=trace_id,
            ),
            timeout=timeout,
        )
        return decode_result(GroupsPeerRegisterResult, rpc_reply)

    async def peer_revoke(
        self,
        *,
        grant: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsPeerRevokeResult:
        """Revoke one target-issued grant using its exact profile scope."""
        params_type = self._executor.params_type(GroupsCommand.PEER_REVOKE)
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.PEER_REVOKE,
            params=params_type.from_fields(grant=grant, profile=profile),
            timeout=timeout,
        )
        return decode_result(GroupsPeerRevokeResult, rpc_reply)

    async def promote(
        self,
        *,
        room_id: str,
        profile: str | None | MISSING = MISSING,
        confirm: bool | None | MISSING = MISSING,
        reason: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsPromoteResult:
        """Continue a replicated room on this gateway at epoch + 1; requires
        confirm=true."""
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.PROMOTE,
            params=GroupsPromoteParams.from_fields(
                room_id=room_id, profile=profile, confirm=confirm, reason=reason
            ),
            timeout=timeout,
        )
        return decode_result(GroupsPromoteResult, rpc_reply)

    async def rename(
        self,
        *,
        room_id: str,
        event_id: str,
        name: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsRenameResult:
        """Rename one hosted room atomically with its replay event."""
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.RENAME,
            params=GroupsRenameParams.from_fields(
                room_id=room_id, event_id=event_id, name=name, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(GroupsRenameResult, rpc_reply)

    async def replica_state(
        self,
        *,
        room_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsReplicaStateResult:
        """The local replica's coverage and authority lineage for one room."""
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.REPLICA_STATE,
            params=GroupsReplicaStateParams.from_fields(
                room_id=room_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(GroupsReplicaStateResult, rpc_reply)

    async def replicate(
        self,
        *,
        room_id: str,
        room_name: str,
        members: builtins.list[RoomMemberInput],
        page: dict[str, Any],
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsReplicateResult:
        """Persist one authority-stamped replay page into the local replica store;
        idempotent."""
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.REPLICATE,
            params=GroupsReplicateParams.from_fields(
                room_id=room_id,
                room_name=room_name,
                members=members,
                page=page,
                profile=profile,
            ),
            timeout=timeout,
        )
        return decode_result(GroupsReplicateResult, rpc_reply)

    async def retry(
        self,
        *,
        room_id: str,
        task_id: str,
        profile: str | None | MISSING = MISSING,
        member_id: str | None | MISSING = MISSING,
        execution_generation: int | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsRetryResult:
        """Retry one indeterminate room task after explicit user confirmation."""
        params_type = self._executor.params_type(GroupsCommand.RETRY)
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.RETRY,
            params=params_type.from_fields(
                room_id=room_id,
                task_id=task_id,
                profile=profile,
                member_id=member_id,
                execution_generation=execution_generation,
            ),
            timeout=timeout,
        )
        return decode_result(GroupsRetryResult, rpc_reply)

    async def send(
        self,
        *,
        room_id: str,
        payload: dict[str, Any],
        profile: str | None | MISSING = MISSING,
        event_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsSendResult:
        """Append one inert message.user event idempotently; the actor is server-
        owned."""
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.SEND,
            params=GroupsSendParams.from_fields(
                room_id=room_id, payload=payload, profile=profile, event_id=event_id
            ),
            timeout=timeout,
        )
        return decode_result(GroupsSendResult, rpc_reply)

    async def state(
        self,
        *,
        room_id: str,
        profile: str | None | MISSING = MISSING,
        include_disbanded: bool | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsStateResult:
        """One hosted room's replay cursor and fenced authority state, plus live
        driver status."""
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.STATE,
            params=GroupsStateParams.from_fields(
                room_id=room_id, profile=profile, include_disbanded=include_disbanded
            ),
            timeout=timeout,
        )
        return decode_result(GroupsStateResult, rpc_reply)

    async def stop(
        self,
        *,
        room_id: str,
        profile: str | None | MISSING = MISSING,
        cancel_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> GroupsStopResult:
        """Durably cancel queued or running work for one hosted room."""
        rpc_reply = await self._executor.execute(
            method=GroupsCommand.STOP,
            params=GroupsStopParams.from_fields(
                room_id=room_id, profile=profile, cancel_id=cancel_id
            ),
            timeout=timeout,
        )
        return decode_result(GroupsStopResult, rpc_reply)
