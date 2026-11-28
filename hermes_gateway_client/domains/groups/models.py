# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams


class CanonicalGroupsPeerInviteParams(RequestParams):
    profile: str | None = None
    room_id: str
    home_install_id: str
    authority_gateway_id: str
    authority_epoch: int
    member_id: str
    ttl_seconds: float = 3600
    status_ttl_seconds: float | MISSING = MISSING


class CanonicalGroupsPeerRegisterParams(RequestParams):
    profile: str | None = None
    room_id: str
    member_id: str
    target_url: str
    target_profile: str
    grant: str
    catalog: dict[str, Any]


class CanonicalGroupsPeerRevokeParams(RequestParams):
    profile: str | None = None
    grant: str


class CanonicalRoomApproveParams(RequestParams):
    profile: str | None = None
    room_id: str
    member_id: str
    task_id: str
    execution_generation: int
    choice: Literal["once", "deny"]
    request_id: str


class CanonicalRoomAttemptParams(RequestParams):
    profile: str | None = None
    room_id: str
    member_id: str
    task_id: str
    execution_generation: int


class GroupsApproveParams(RequestParams):
    profile: str | None = None
    room_id: str
    member_id: str
    task_id: str
    execution_generation: int
    choice: Annotated[
        Literal["once", "session", "always", "deny"], Field(title="ApprovalChoice")
    ]
    request_id: str


class GroupsApproveResult(IncomingModel):
    approved: bool = True
    result: dict[str, Any]


class GroupsAttachmentDownloadParams(RequestParams):
    profile: str | None = None
    room_id: str
    event_id: str
    attachment_id: str


class GroupsAttachmentUploadParams(RequestParams):
    profile: str | None = None
    room_id: str
    upload_id: str
    kind: str
    name: str
    mime: str
    data_base64: str


class GroupsCapabilitiesParams(RequestParams):
    profile: str | None = None


class GroupsChangedPayload(IncomingModel):
    room_ids: Annotated[list[str] | None, Field(title="Room Ids")] = None
    broadcast_id: str | None = None


class GroupsContextParams(RequestParams):
    profile: str | None = None
    room_id: str
    event_id: str
    purpose: str
    notes: str
    routing: Literal["everyone", "lead", "auto"] | None = None
    lead_member_id: str | None = None


class GroupsContinueParams(RequestParams):
    profile: str | None = None
    room_id: str
    discussion_event_id: str


class GroupsDemoteParams(RequestParams):
    profile: str | None = None
    room_id: str
    observed_gateway_id: str
    observed_epoch: int


class GroupsDemoteResult(IncomingModel):
    room_id: str
    authority_gateway_id: str
    authority_epoch: int
    idempotent: bool


class GroupsDisbandParams(RequestParams):
    profile: str | None = None
    room_id: str
    cancel_id: str | None = None


class GroupsDiscardParams(RequestParams):
    profile: str | None = None
    room_id: str
    member_id: str
    task_id: str
    execution_generation: int


class GroupsListParams(RequestParams):
    profile: str | None = None
    include_disbanded: bool | None = None
    limit: int | None = None
    offset: int | None = None


class GroupsLogParams(RequestParams):
    profile: str | None = None
    room_id: str
    since_seq: int | None = None
    limit: int | None = None
    include_disbanded: bool | None = None


class GroupsPeerInviteParams(RequestParams):
    profile: str | None = None
    room_id: str | None = None
    home_install_id: str | None = None
    authority_gateway_id: str | None = None
    authority_epoch: int | None = None
    member_id: str | None = None
    grant_id: str | None = None
    ttl_seconds: float | None = None
    status_ttl_seconds: float | None = None


class GroupsPeerRegisterParams(RequestParams):
    profile: str | None = None
    room_id: str
    member_id: str
    target_url: str
    target_profile: str
    grant: str
    catalog: dict[str, Any]
    cancellation_scope_id: str | None = None
    trace_id: str | None = None


class GroupsPeerRegisterResult(IncomingModel):
    registered: bool = True
    mode: str
    transport_security: str
    target_install_id: str
    target_profile: str


class GroupsPeerRevokeParams(RequestParams):
    profile: str | None = None
    grant: str


class GroupsPeerRevokeResult(IncomingModel):
    revoked: bool = True


class GroupsPromoteParams(RequestParams):
    profile: str | None = None
    room_id: str
    confirm: bool | None = None
    reason: str | None = None


class GroupsPromoteResult(IncomingModel):
    room_id: str
    authority_gateway_id: str
    authority_epoch: int
    previous_gateway_id: str
    previous_epoch: int
    claim_seq: int
    latest_seq: int


class GroupsRenameParams(RequestParams):
    profile: str | None = None
    room_id: str
    event_id: str
    name: str


class GroupsReplicaStateParams(RequestParams):
    profile: str | None = None
    room_id: str


class GroupsRetryParams(RequestParams):
    profile: str | None = None
    room_id: str
    task_id: str
    member_id: str | None = None
    execution_generation: int | None = None


class GroupsSendParams(RequestParams):
    profile: str | None = None
    room_id: str
    event_id: str | None = None
    payload: dict[str, Any]


class GroupsStateParams(RequestParams):
    profile: str | None = None
    room_id: str
    include_disbanded: bool | None = None


class GroupsStopParams(RequestParams):
    profile: str | None = None
    room_id: str
    cancel_id: str | None = None


class GroupsStopResult(IncomingModel):
    cancelled: int


class PeerRouteStatus(IncomingModel):
    room_id: str
    member_id: str
    status: str


class RoomActor(IncomingModel):
    kind: str
    id: str
    profile: str | None = None
    display_name: str | None = None
    connection_id: str | None = None


class RoomAttachment(IncomingModel):
    attachment_id: str
    kind: str
    name: str
    size: int
    mime: str
    sha256: str
    state: str
    created_at: float
    idempotent: bool
    event_id: str | None = None


class RoomAttachmentBytes(IncomingModel):
    attachment_id: str
    kind: str
    name: str
    size: int
    mime: str
    sha256: str
    state: str
    created_at: float
    idempotent: bool
    event_id: str | None = None
    data_base64: str


class RoomAuthority(IncomingModel):
    gateway_id: str
    epoch: int


class RoomContext(IncomingModel):
    purpose: str
    notes: str
    routing: Literal["everyone", "lead", "auto"] = "everyone"
    lead_member_id: str = ""


class RoomEvent(IncomingModel):
    room_id: str
    seq: int
    event_id: str
    kind: str
    actor: RoomActor
    authority_epoch: int | None = None
    payload: dict[str, Any]
    created_at: float
    idempotent: bool = False


class RoomExecutionPolicy(IncomingModel):
    version: int
    target_profile: str
    enabled_toolsets: Annotated[list[str], Field(title="Enabled Toolsets")]
    approval_mode: str
    max_iterations: int
    policy_digest: str


class RoomLinkEndpoint(IncomingModel):
    available: bool
    url: str | None = None
    transport_security: str | None = None
    reason: str | None = None


class RoomMember(IncomingModel):
    member_id: str | None = None
    profile: str | None = None
    handle: str | None = None
    display_name: str | None = None
    target: Annotated[dict[str, Any] | None, Field(title="Target")] = None


class RoomMemberActivity(IncomingModel):
    member_id: str
    status: str
    thread_id: str | None = None
    round_index: int | None = None
    started_at: float | None = None
    tool: str | None = None
    progress_at: float | None = None


class RoomMemberInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    member_id: str | None = None
    profile: str | None = None
    handle: str | None = None
    display_name: str | None = None
    target: Annotated[dict[str, Any] | None, Field(title="Target")] = None


class RoomTaskReceipt(IncomingModel):
    room_id: str
    task_id: str
    thread_id: str
    turn_id: str
    status: str
    execution_generation: int
    cancel_generation: int


class RoomTombstone(IncomingModel):
    room_id: str
    disbanded_at: float
    idempotent: bool
    history_expired: bool | None = None
    event: RoomEvent | None = None


class CanonicalRoomCreateParams(RequestParams):
    profile: str | None = None
    room_id: str
    name: str
    members: Annotated[list[RoomMemberInput], Field(title="Members")]


class GroupsContextResult(IncomingModel):
    context: RoomContext
    event: RoomEvent


class GroupsContinueResult(IncomingModel):
    continued: bool = True
    event: RoomEvent


class GroupsCreateParams(RequestParams):
    profile: str | None = None
    room_id: str
    name: str
    members: Annotated[list[RoomMemberInput], Field(title="Members")]
    authority_gateway_id: str | None = None


class GroupsDisbandResult(IncomingModel):
    tombstone: RoomTombstone


class GroupsDiscardResult(IncomingModel):
    discarded: bool = True
    task: RoomTaskReceipt


class GroupsLogResult(IncomingModel):
    events: Annotated[list[RoomEvent], Field(title="Events")]
    cursor: int
    latest_seq: int
    has_more: bool
    authority: RoomAuthority


class GroupsReplicaStateResult(IncomingModel):
    room_id: str
    name: str
    members: Annotated[list[RoomMember], Field(title="Members")]
    authority: RoomAuthority
    last_seq: int
    latest_seq: int
    event_bytes: int
    created_at: float
    updated_at: float


class GroupsReplicateParams(RequestParams):
    profile: str | None = None
    room_id: str
    room_name: str
    members: Annotated[list[RoomMemberInput], Field(title="Members")]
    page: dict[str, Any]


class GroupsReplicateResult(IncomingModel):
    room_id: str
    stored_seq: int
    ingested: int
    authority: RoomAuthority
    caught_up: bool


class GroupsRetryResult(IncomingModel):
    retried: bool = True
    task: RoomTaskReceipt


class GroupsSendResult(IncomingModel):
    event: RoomEvent
    client_event_id: str | None = None
    accepted: bool = True
    driver_started: bool = True


class Room(IncomingModel):
    room_id: str
    name: str
    members: Annotated[list[RoomMember], Field(title="Members")]
    authority_gateway_id: str
    authority_epoch: int
    revision: int
    created_at: float
    updated_at: float
    idempotent: bool = False
    disbanded_at: float | None = None
    latest_seq: int | None = None
    adopted: bool | None = None
    claim_event: RoomEvent | None = None
    authority_claim: RoomEvent | None = None
    event: RoomEvent | None = None


class RoomDriverStatus(IncomingModel):
    running: bool
    working: bool
    blocked: bool
    counts: dict[str, int]
    pending_actions: Annotated[list[dict[str, Any]], Field(title="Pending Actions")]
    member_activity: Annotated[
        list[RoomMemberActivity] | MISSING, Field(title="Member Activity")
    ] = MISSING
    last_error: str | None = None
    max_rounds: int | None = None
    max_continues: int | None = None
    routing_modes: Annotated[list[str] | None, Field(title="Routing Modes")] = None
    peer_routes: Annotated[list[PeerRouteStatus], Field(title="Peer Routes")]


class RoomLinkCatalog(IncomingModel):
    installation_id: str
    protocol_versions: Annotated[list[int], Field(title="Protocol Versions")]
    link_modes: Annotated[list[str], Field(title="Link Modes")]
    persistent_process: bool
    text: bool
    attachments: bool
    execution_policy: RoomExecutionPolicy
    catalog_digest: str
    endpoint: RoomLinkEndpoint | None = None


class RoomLinkStatus(IncomingModel):
    enabled: bool
    profile: str | None = None
    catalog: RoomLinkCatalog | None = None
    endpoint: RoomLinkEndpoint | None = None
    reason: str | None = None


class GroupsCapabilitiesResult(IncomingModel):
    protocol_version: int
    driver: bool
    persistent_process: bool
    authority_gateway_id: str
    room_link: RoomLinkStatus
    features: Annotated[list[str], Field(title="Features")]
    methods: Annotated[list[str], Field(title="Methods")]
    max_log_limit: int
    seatable_profiles: Annotated[list[str] | None, Field(title="Seatable Profiles")] = (
        None
    )


class GroupsCreateResult(IncomingModel):
    room: Room


class GroupsListResult(IncomingModel):
    rooms: Annotated[list[Room], Field(title="Rooms")]
    next_offset: int | None = None


class GroupsPeerInviteResult(IncomingModel):
    grant: str
    target_profile: str
    catalog: RoomLinkCatalog
    endpoint: RoomLinkEndpoint


class GroupsRenameResult(IncomingModel):
    room: Room


class GroupsStateResult(IncomingModel):
    room: Room
    driver_status: RoomDriverStatus | None = None
    context: RoomContext | None = None
    change_events: bool | None = None
