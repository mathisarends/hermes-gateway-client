# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class GroupsAPI(Namespace):
    async def approve(
        self,
        params: models.GroupsApproveParams | models.CanonicalRoomApproveParams,
        *,
        timeout: float = 30,
    ) -> models.GroupsApproveResult:
        return cast(
            models.GroupsApproveResult,
            await self._invoke("groups.approve", params, timeout),
        )

    async def attachment_download(
        self, params: models.GroupsAttachmentDownloadParams, *, timeout: float = 30
    ) -> models.RoomAttachmentBytes:
        return cast(
            models.RoomAttachmentBytes,
            await self._invoke("groups.attachment.download", params, timeout),
        )

    async def attachment_upload(
        self, params: models.GroupsAttachmentUploadParams, *, timeout: float = 30
    ) -> models.RoomAttachment:
        return cast(
            models.RoomAttachment,
            await self._invoke("groups.attachment.upload", params, timeout),
        )

    async def capabilities(
        self, params: models.GroupsCapabilitiesParams, *, timeout: float = 30
    ) -> models.GroupsCapabilitiesResult:
        return cast(
            models.GroupsCapabilitiesResult,
            await self._invoke("groups.capabilities", params, timeout),
        )

    async def context(
        self, params: models.GroupsContextParams, *, timeout: float = 30
    ) -> models.GroupsContextResult:
        return cast(
            models.GroupsContextResult,
            await self._invoke("groups.context", params, timeout),
        )

    async def continue_(
        self, params: models.GroupsContinueParams, *, timeout: float = 30
    ) -> models.GroupsContinueResult:
        return cast(
            models.GroupsContinueResult,
            await self._invoke("groups.continue", params, timeout),
        )

    async def create(
        self,
        params: models.GroupsCreateParams | models.CanonicalRoomCreateParams,
        *,
        timeout: float = 30,
    ) -> models.GroupsCreateResult:
        return cast(
            models.GroupsCreateResult,
            await self._invoke("groups.create", params, timeout),
        )

    async def demote(
        self, params: models.GroupsDemoteParams, *, timeout: float = 30
    ) -> models.GroupsDemoteResult:
        return cast(
            models.GroupsDemoteResult,
            await self._invoke("groups.demote", params, timeout),
        )

    async def disband(
        self, params: models.GroupsDisbandParams, *, timeout: float = 30
    ) -> models.GroupsDisbandResult:
        return cast(
            models.GroupsDisbandResult,
            await self._invoke("groups.disband", params, timeout),
        )

    async def discard(
        self, params: models.GroupsDiscardParams, *, timeout: float = 30
    ) -> models.GroupsDiscardResult:
        return cast(
            models.GroupsDiscardResult,
            await self._invoke("groups.discard", params, timeout),
        )

    async def list(
        self, params: models.GroupsListParams, *, timeout: float = 30
    ) -> models.GroupsListResult:
        return cast(
            models.GroupsListResult, await self._invoke("groups.list", params, timeout)
        )

    async def log(
        self, params: models.GroupsLogParams, *, timeout: float = 30
    ) -> models.GroupsLogResult:
        return cast(
            models.GroupsLogResult, await self._invoke("groups.log", params, timeout)
        )

    async def peer_invite(
        self,
        params: models.GroupsPeerInviteParams | models.CanonicalGroupsPeerInviteParams,
        *,
        timeout: float = 30,
    ) -> models.GroupsPeerInviteResult:
        return cast(
            models.GroupsPeerInviteResult,
            await self._invoke("groups.peer.invite", params, timeout),
        )

    async def peer_register(
        self,
        params: models.GroupsPeerRegisterParams
        | models.CanonicalGroupsPeerRegisterParams,
        *,
        timeout: float = 30,
    ) -> models.GroupsPeerRegisterResult:
        return cast(
            models.GroupsPeerRegisterResult,
            await self._invoke("groups.peer.register", params, timeout),
        )

    async def peer_revoke(
        self,
        params: models.GroupsPeerRevokeParams | models.CanonicalGroupsPeerRevokeParams,
        *,
        timeout: float = 30,
    ) -> models.GroupsPeerRevokeResult:
        return cast(
            models.GroupsPeerRevokeResult,
            await self._invoke("groups.peer.revoke", params, timeout),
        )

    async def promote(
        self, params: models.GroupsPromoteParams, *, timeout: float = 30
    ) -> models.GroupsPromoteResult:
        return cast(
            models.GroupsPromoteResult,
            await self._invoke("groups.promote", params, timeout),
        )

    async def rename(
        self, params: models.GroupsRenameParams, *, timeout: float = 30
    ) -> models.GroupsRenameResult:
        return cast(
            models.GroupsRenameResult,
            await self._invoke("groups.rename", params, timeout),
        )

    async def replica_state(
        self, params: models.GroupsReplicaStateParams, *, timeout: float = 30
    ) -> models.GroupsReplicaStateResult:
        return cast(
            models.GroupsReplicaStateResult,
            await self._invoke("groups.replica_state", params, timeout),
        )

    async def replicate(
        self, params: models.GroupsReplicateParams, *, timeout: float = 30
    ) -> models.GroupsReplicateResult:
        return cast(
            models.GroupsReplicateResult,
            await self._invoke("groups.replicate", params, timeout),
        )

    async def retry(
        self,
        params: models.GroupsRetryParams | models.CanonicalRoomAttemptParams,
        *,
        timeout: float = 30,
    ) -> models.GroupsRetryResult:
        return cast(
            models.GroupsRetryResult,
            await self._invoke("groups.retry", params, timeout),
        )

    async def send(
        self, params: models.GroupsSendParams, *, timeout: float = 30
    ) -> models.GroupsSendResult:
        return cast(
            models.GroupsSendResult, await self._invoke("groups.send", params, timeout)
        )

    async def state(
        self, params: models.GroupsStateParams, *, timeout: float = 30
    ) -> models.GroupsStateResult:
        return cast(
            models.GroupsStateResult,
            await self._invoke("groups.state", params, timeout),
        )

    async def stop(
        self, params: models.GroupsStopParams, *, timeout: float = 30
    ) -> models.GroupsStopResult:
        return cast(
            models.GroupsStopResult, await self._invoke("groups.stop", params, timeout)
        )
