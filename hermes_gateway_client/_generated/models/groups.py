# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from ._missing import MISSING


class CanonicalGroupsPeerInviteParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    home_install_id: Annotated[str, Field(title="Home Install Id")]
    authority_gateway_id: Annotated[str, Field(title="Authority Gateway Id")]
    authority_epoch: Annotated[int, Field(title="Authority Epoch")]
    member_id: Annotated[str, Field(title="Member Id")]
    ttl_seconds: Annotated[float, Field(title="Ttl Seconds")] = 3600
    status_ttl_seconds: Annotated[
        float | MISSING, Field(title="Status Ttl Seconds")
    ] = MISSING


class CanonicalGroupsPeerRegisterParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    member_id: Annotated[str, Field(title="Member Id")]
    target_url: Annotated[str, Field(title="Target Url")]
    target_profile: Annotated[str, Field(title="Target Profile")]
    grant: Annotated[str, Field(title="Grant")]
    catalog: Annotated[dict[str, Any], Field(title="Catalog")]


class CanonicalGroupsPeerRevokeParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    grant: Annotated[str, Field(title="Grant")]


class CanonicalRoomApproveParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    member_id: Annotated[str, Field(title="Member Id")]
    task_id: Annotated[str, Field(title="Task Id")]
    execution_generation: Annotated[int, Field(title="Execution Generation")]
    choice: Annotated[Literal["once", "deny"], Field(title="Choice")]
    request_id: Annotated[str, Field(title="Request Id")]


class CanonicalRoomAttemptParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    member_id: Annotated[str, Field(title="Member Id")]
    task_id: Annotated[str, Field(title="Task Id")]
    execution_generation: Annotated[int, Field(title="Execution Generation")]


class GroupsApproveParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    member_id: Annotated[str, Field(title="Member Id")]
    task_id: Annotated[str, Field(title="Task Id")]
    execution_generation: Annotated[int, Field(title="Execution Generation")]
    choice: Annotated[
        Literal["once", "session", "always", "deny"], Field(title="ApprovalChoice")
    ]
    request_id: Annotated[str, Field(title="Request Id")]


class GroupsApproveResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    approved: Annotated[bool, Field(title="Approved")] = True
    result: Annotated[dict[str, Any], Field(title="Result")]


class GroupsAttachmentDownloadParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    event_id: Annotated[str, Field(title="Event Id")]
    attachment_id: Annotated[str, Field(title="Attachment Id")]


class GroupsAttachmentUploadParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    upload_id: Annotated[str, Field(title="Upload Id")]
    kind: Annotated[str, Field(title="Kind")]
    name: Annotated[str, Field(title="Name")]
    mime: Annotated[str, Field(title="Mime")]
    data_base64: Annotated[str, Field(title="Data Base64")]


class GroupsCapabilitiesParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None


class GroupsChangedPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    room_ids: Annotated[list[str] | None, Field(title="Room Ids")] = None
    broadcast_id: Annotated[str | None, Field(title="Broadcast Id")] = None


class GroupsContextParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    event_id: Annotated[str, Field(title="Event Id")]
    purpose: Annotated[str, Field(title="Purpose")]
    notes: Annotated[str, Field(title="Notes")]
    routing: Annotated[
        Literal["everyone", "lead", "auto"] | None, Field(title="Routing")
    ] = None
    lead_member_id: Annotated[str | None, Field(title="Lead Member Id")] = None


class GroupsContinueParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    discussion_event_id: Annotated[str, Field(title="Discussion Event Id")]


class GroupsDemoteParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    observed_gateway_id: Annotated[str, Field(title="Observed Gateway Id")]
    observed_epoch: Annotated[int, Field(title="Observed Epoch")]


class GroupsDemoteResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    room_id: Annotated[str, Field(title="Room Id")]
    authority_gateway_id: Annotated[str, Field(title="Authority Gateway Id")]
    authority_epoch: Annotated[int, Field(title="Authority Epoch")]
    idempotent: Annotated[bool, Field(title="Idempotent")]


class GroupsDisbandParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    cancel_id: Annotated[str | None, Field(title="Cancel Id")] = None


class GroupsDiscardParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    member_id: Annotated[str, Field(title="Member Id")]
    task_id: Annotated[str, Field(title="Task Id")]
    execution_generation: Annotated[int, Field(title="Execution Generation")]


class GroupsListParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    include_disbanded: Annotated[bool | None, Field(title="Include Disbanded")] = None
    limit: Annotated[int | None, Field(title="Limit")] = None
    offset: Annotated[int | None, Field(title="Offset")] = None


class GroupsLogParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    since_seq: Annotated[int | None, Field(title="Since Seq")] = None
    limit: Annotated[int | None, Field(title="Limit")] = None
    include_disbanded: Annotated[bool | None, Field(title="Include Disbanded")] = None


class GroupsPeerInviteParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str | None, Field(title="Room Id")] = None
    home_install_id: Annotated[str | None, Field(title="Home Install Id")] = None
    authority_gateway_id: Annotated[str | None, Field(title="Authority Gateway Id")] = (
        None
    )
    authority_epoch: Annotated[int | None, Field(title="Authority Epoch")] = None
    member_id: Annotated[str | None, Field(title="Member Id")] = None
    grant_id: Annotated[str | None, Field(title="Grant Id")] = None
    ttl_seconds: Annotated[float | None, Field(title="Ttl Seconds")] = None
    status_ttl_seconds: Annotated[float | None, Field(title="Status Ttl Seconds")] = (
        None
    )


class GroupsPeerRegisterParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    member_id: Annotated[str, Field(title="Member Id")]
    target_url: Annotated[str, Field(title="Target Url")]
    target_profile: Annotated[str, Field(title="Target Profile")]
    grant: Annotated[str, Field(title="Grant")]
    catalog: Annotated[dict[str, Any], Field(title="Catalog")]
    cancellation_scope_id: Annotated[
        str | None, Field(title="Cancellation Scope Id")
    ] = None
    trace_id: Annotated[str | None, Field(title="Trace Id")] = None


class GroupsPeerRegisterResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    registered: Annotated[bool, Field(title="Registered")] = True
    mode: Annotated[str, Field(title="Mode")]
    transport_security: Annotated[str, Field(title="Transport Security")]
    target_install_id: Annotated[str, Field(title="Target Install Id")]
    target_profile: Annotated[str, Field(title="Target Profile")]


class GroupsPeerRevokeParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    grant: Annotated[str, Field(title="Grant")]


class GroupsPeerRevokeResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    revoked: Annotated[bool, Field(title="Revoked")] = True


class GroupsPromoteParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    confirm: Annotated[bool | None, Field(title="Confirm")] = None
    reason: Annotated[str | None, Field(title="Reason")] = None


class GroupsPromoteResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    room_id: Annotated[str, Field(title="Room Id")]
    authority_gateway_id: Annotated[str, Field(title="Authority Gateway Id")]
    authority_epoch: Annotated[int, Field(title="Authority Epoch")]
    previous_gateway_id: Annotated[str, Field(title="Previous Gateway Id")]
    previous_epoch: Annotated[int, Field(title="Previous Epoch")]
    claim_seq: Annotated[int, Field(title="Claim Seq")]
    latest_seq: Annotated[int, Field(title="Latest Seq")]


class GroupsRenameParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    event_id: Annotated[str, Field(title="Event Id")]
    name: Annotated[str, Field(title="Name")]


class GroupsReplicaStateParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]


class GroupsRetryParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    task_id: Annotated[str, Field(title="Task Id")]
    member_id: Annotated[str | None, Field(title="Member Id")] = None
    execution_generation: Annotated[int | None, Field(title="Execution Generation")] = (
        None
    )


class GroupsSendParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    event_id: Annotated[str | None, Field(title="Event Id")] = None
    payload: Annotated[dict[str, Any], Field(title="Payload")]


class GroupsStateParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    include_disbanded: Annotated[bool | None, Field(title="Include Disbanded")] = None


class GroupsStopParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    cancel_id: Annotated[str | None, Field(title="Cancel Id")] = None


class GroupsStopResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    cancelled: Annotated[int, Field(title="Cancelled")]


class PeerRouteStatus(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    room_id: Annotated[str, Field(title="Room Id")]
    member_id: Annotated[str, Field(title="Member Id")]
    status: Annotated[str, Field(title="Status")]


class RoomActor(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    kind: Annotated[str, Field(title="Kind")]
    id: Annotated[str, Field(title="Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    display_name: Annotated[str | None, Field(title="Display Name")] = None
    connection_id: Annotated[str | None, Field(title="Connection Id")] = None


class RoomAttachment(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    attachment_id: Annotated[str, Field(title="Attachment Id")]
    kind: Annotated[str, Field(title="Kind")]
    name: Annotated[str, Field(title="Name")]
    size: Annotated[int, Field(title="Size")]
    mime: Annotated[str, Field(title="Mime")]
    sha256: Annotated[str, Field(title="Sha256")]
    state: Annotated[str, Field(title="State")]
    created_at: Annotated[float, Field(title="Created At")]
    idempotent: Annotated[bool, Field(title="Idempotent")]
    event_id: Annotated[str | None, Field(title="Event Id")] = None


class RoomAttachmentBytes(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    attachment_id: Annotated[str, Field(title="Attachment Id")]
    kind: Annotated[str, Field(title="Kind")]
    name: Annotated[str, Field(title="Name")]
    size: Annotated[int, Field(title="Size")]
    mime: Annotated[str, Field(title="Mime")]
    sha256: Annotated[str, Field(title="Sha256")]
    state: Annotated[str, Field(title="State")]
    created_at: Annotated[float, Field(title="Created At")]
    idempotent: Annotated[bool, Field(title="Idempotent")]
    event_id: Annotated[str | None, Field(title="Event Id")] = None
    data_base64: Annotated[str, Field(title="Data Base64")]


class RoomAuthority(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    gateway_id: Annotated[str, Field(title="Gateway Id")]
    epoch: Annotated[int, Field(title="Epoch")]


class RoomContext(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    purpose: Annotated[str, Field(title="Purpose")]
    notes: Annotated[str, Field(title="Notes")]
    routing: Annotated[Literal["everyone", "lead", "auto"], Field(title="Routing")] = (
        "everyone"
    )
    lead_member_id: Annotated[str, Field(title="Lead Member Id")] = ""


class RoomEvent(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    room_id: Annotated[str, Field(title="Room Id")]
    seq: Annotated[int, Field(title="Seq")]
    event_id: Annotated[str, Field(title="Event Id")]
    kind: Annotated[str, Field(title="Kind")]
    actor: RoomActor
    authority_epoch: Annotated[int | None, Field(title="Authority Epoch")] = None
    payload: Annotated[dict[str, Any], Field(title="Payload")]
    created_at: Annotated[float, Field(title="Created At")]
    idempotent: Annotated[bool, Field(title="Idempotent")] = False


class RoomExecutionPolicy(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    version: Annotated[int, Field(title="Version")]
    target_profile: Annotated[str, Field(title="Target Profile")]
    enabled_toolsets: Annotated[list[str], Field(title="Enabled Toolsets")]
    approval_mode: Annotated[str, Field(title="Approval Mode")]
    max_iterations: Annotated[int, Field(title="Max Iterations")]
    policy_digest: Annotated[str, Field(title="Policy Digest")]


class RoomLinkEndpoint(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    available: Annotated[bool, Field(title="Available")]
    url: Annotated[str | None, Field(title="Url")] = None
    transport_security: Annotated[str | None, Field(title="Transport Security")] = None
    reason: Annotated[str | None, Field(title="Reason")] = None


class RoomMember(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    member_id: Annotated[str | None, Field(title="Member Id")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None
    handle: Annotated[str | None, Field(title="Handle")] = None
    display_name: Annotated[str | None, Field(title="Display Name")] = None
    target: Annotated[dict[str, Any] | None, Field(title="Target")] = None


class RoomMemberActivity(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    member_id: Annotated[str, Field(title="Member Id")]
    status: Annotated[str, Field(title="Status")]
    thread_id: Annotated[str | None, Field(title="Thread Id")] = None
    round_index: Annotated[int | None, Field(title="Round Index")] = None
    started_at: Annotated[float | None, Field(title="Started At")] = None
    tool: Annotated[str | None, Field(title="Tool")] = None
    progress_at: Annotated[float | None, Field(title="Progress At")] = None


class RoomMemberInput(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    member_id: Annotated[str | None, Field(title="Member Id")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None
    handle: Annotated[str | None, Field(title="Handle")] = None
    display_name: Annotated[str | None, Field(title="Display Name")] = None
    target: Annotated[dict[str, Any] | None, Field(title="Target")] = None


class RoomTaskReceipt(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    room_id: Annotated[str, Field(title="Room Id")]
    task_id: Annotated[str, Field(title="Task Id")]
    thread_id: Annotated[str, Field(title="Thread Id")]
    turn_id: Annotated[str, Field(title="Turn Id")]
    status: Annotated[str, Field(title="Status")]
    execution_generation: Annotated[int, Field(title="Execution Generation")]
    cancel_generation: Annotated[int, Field(title="Cancel Generation")]


class RoomTombstone(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    room_id: Annotated[str, Field(title="Room Id")]
    disbanded_at: Annotated[float, Field(title="Disbanded At")]
    idempotent: Annotated[bool, Field(title="Idempotent")]
    history_expired: Annotated[bool | None, Field(title="History Expired")] = None
    event: RoomEvent | None = None


class CanonicalRoomCreateParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    name: Annotated[str, Field(title="Name")]
    members: Annotated[list[RoomMemberInput], Field(title="Members")]


class GroupsContextResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    context: RoomContext
    event: RoomEvent


class GroupsContinueResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    continued: Annotated[bool, Field(title="Continued")] = True
    event: RoomEvent


class GroupsCreateParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    name: Annotated[str, Field(title="Name")]
    members: Annotated[list[RoomMemberInput], Field(title="Members")]
    authority_gateway_id: Annotated[str | None, Field(title="Authority Gateway Id")] = (
        None
    )


class GroupsDisbandResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    tombstone: RoomTombstone


class GroupsDiscardResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    discarded: Annotated[bool, Field(title="Discarded")] = True
    task: RoomTaskReceipt


class GroupsLogResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    events: Annotated[list[RoomEvent], Field(title="Events")]
    cursor: Annotated[int, Field(title="Cursor")]
    latest_seq: Annotated[int, Field(title="Latest Seq")]
    has_more: Annotated[bool, Field(title="Has More")]
    authority: RoomAuthority


class GroupsReplicaStateResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    room_id: Annotated[str, Field(title="Room Id")]
    name: Annotated[str, Field(title="Name")]
    members: Annotated[list[RoomMember], Field(title="Members")]
    authority: RoomAuthority
    last_seq: Annotated[int, Field(title="Last Seq")]
    latest_seq: Annotated[int, Field(title="Latest Seq")]
    event_bytes: Annotated[int, Field(title="Event Bytes")]
    created_at: Annotated[float, Field(title="Created At")]
    updated_at: Annotated[float, Field(title="Updated At")]


class GroupsReplicateParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    room_id: Annotated[str, Field(title="Room Id")]
    room_name: Annotated[str, Field(title="Room Name")]
    members: Annotated[list[RoomMemberInput], Field(title="Members")]
    page: Annotated[dict[str, Any], Field(title="Page")]


class GroupsReplicateResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    room_id: Annotated[str, Field(title="Room Id")]
    stored_seq: Annotated[int, Field(title="Stored Seq")]
    ingested: Annotated[int, Field(title="Ingested")]
    authority: RoomAuthority
    caught_up: Annotated[bool, Field(title="Caught Up")]


class GroupsRetryResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    retried: Annotated[bool, Field(title="Retried")] = True
    task: RoomTaskReceipt


class GroupsSendResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    event: RoomEvent
    client_event_id: Annotated[str | None, Field(title="Client Event Id")] = None
    accepted: Annotated[bool, Field(title="Accepted")] = True
    driver_started: Annotated[bool, Field(title="Driver Started")] = True


class Room(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    room_id: Annotated[str, Field(title="Room Id")]
    name: Annotated[str, Field(title="Name")]
    members: Annotated[list[RoomMember], Field(title="Members")]
    authority_gateway_id: Annotated[str, Field(title="Authority Gateway Id")]
    authority_epoch: Annotated[int, Field(title="Authority Epoch")]
    revision: Annotated[int, Field(title="Revision")]
    created_at: Annotated[float, Field(title="Created At")]
    updated_at: Annotated[float, Field(title="Updated At")]
    idempotent: Annotated[bool, Field(title="Idempotent")] = False
    disbanded_at: Annotated[float | None, Field(title="Disbanded At")] = None
    latest_seq: Annotated[int | None, Field(title="Latest Seq")] = None
    adopted: Annotated[bool | None, Field(title="Adopted")] = None
    claim_event: RoomEvent | None = None
    authority_claim: RoomEvent | None = None
    event: RoomEvent | None = None


class RoomDriverStatus(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    running: Annotated[bool, Field(title="Running")]
    working: Annotated[bool, Field(title="Working")]
    blocked: Annotated[bool, Field(title="Blocked")]
    counts: Annotated[dict[str, int], Field(title="Counts")]
    pending_actions: Annotated[list[dict[str, Any]], Field(title="Pending Actions")]
    member_activity: Annotated[
        list[RoomMemberActivity] | MISSING, Field(title="Member Activity")
    ] = MISSING
    last_error: Annotated[str | None, Field(title="Last Error")] = None
    max_rounds: Annotated[int | None, Field(title="Max Rounds")] = None
    max_continues: Annotated[int | None, Field(title="Max Continues")] = None
    routing_modes: Annotated[list[str] | None, Field(title="Routing Modes")] = None
    peer_routes: Annotated[list[PeerRouteStatus], Field(title="Peer Routes")]


class RoomLinkCatalog(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    installation_id: Annotated[str, Field(title="Installation Id")]
    protocol_versions: Annotated[list[int], Field(title="Protocol Versions")]
    link_modes: Annotated[list[str], Field(title="Link Modes")]
    persistent_process: Annotated[bool, Field(title="Persistent Process")]
    text: Annotated[bool, Field(title="Text")]
    attachments: Annotated[bool, Field(title="Attachments")]
    execution_policy: RoomExecutionPolicy
    catalog_digest: Annotated[str, Field(title="Catalog Digest")]
    endpoint: RoomLinkEndpoint | None = None


class RoomLinkStatus(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    enabled: Annotated[bool, Field(title="Enabled")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    catalog: RoomLinkCatalog | None = None
    endpoint: RoomLinkEndpoint | None = None
    reason: Annotated[str | None, Field(title="Reason")] = None


class GroupsCapabilitiesResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    protocol_version: Annotated[int, Field(title="Protocol Version")]
    driver: Annotated[bool, Field(title="Driver")]
    persistent_process: Annotated[bool, Field(title="Persistent Process")]
    authority_gateway_id: Annotated[str, Field(title="Authority Gateway Id")]
    room_link: RoomLinkStatus
    features: Annotated[list[str], Field(title="Features")]
    methods: Annotated[list[str], Field(title="Methods")]
    max_log_limit: Annotated[int, Field(title="Max Log Limit")]
    seatable_profiles: Annotated[list[str] | None, Field(title="Seatable Profiles")] = (
        None
    )


class GroupsCreateResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    room: Room


class GroupsListResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    rooms: Annotated[list[Room], Field(title="Rooms")]
    next_offset: Annotated[int | None, Field(title="Next Offset")] = None


class GroupsPeerInviteResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    grant: Annotated[str, Field(title="Grant")]
    target_profile: Annotated[str, Field(title="Target Profile")]
    catalog: RoomLinkCatalog
    endpoint: RoomLinkEndpoint


class GroupsRenameResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    room: Room


class GroupsStateResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    room: Room
    driver_status: RoomDriverStatus | None = None
    context: RoomContext | None = None
    change_events: Annotated[bool | None, Field(title="Change Events")] = None
