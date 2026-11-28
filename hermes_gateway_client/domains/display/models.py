# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._model import IncomingModel, RequestParams


class DisplayImageSwitch(IncomingModel):
    current_image: str
    target_image: str
    containers: int


class DisplayInstallLogPayload(IncomingModel):
    profile_key: str
    line: str


class DisplayInstallResult(IncomingModel):
    started: bool
    command: str | None = None
    profile_key: str


class DisplayInstallSudoParams(IncomingModel):
    session_id: str
    profile_key: str


class DisplayLease(IncomingModel):
    holder: Annotated[Literal["agent", "human"], Field(title="LeaseHolder")]
    viewer_id: Annotated[None, Field(None)] = None
    viewer_hash: str | None = None
    since: float
    epoch: int
    reason: str = ""


class DisplayLeaseAcquireParams(RequestParams):
    profile: str | None = None
    viewer_id: str
    reason: str | None = None


class DisplayLeasePayload(IncomingModel):
    profile_key: str
    lease: DisplayLease


class DisplayLeaseReleaseParams(RequestParams):
    profile: str | None = None
    viewer_id: str | None = None
    force: bool | None = None


class DisplayLeaseResult(IncomingModel):
    lease: DisplayLease


class DisplayObserveParams(RequestParams):
    profile: str | None = None
    viewer_id: str | None = None


class DisplayObserveResult(IncomingModel):
    profile: str
    supported: bool
    installed: bool
    missing: Annotated[list[str], Field(title="Missing")]
    running: bool
    pid: int | None = None
    display: str | None = None
    socket: str | None = None
    geometry: str
    install_command: str | None = None
    browser: str | None = None
    blocker: str | None = None
    memory_available_mb: int | None = None
    memory_limit_mb: int | None = None
    placement: str = "gateway"
    image_switch: DisplayImageSwitch | None = None
    lease: DisplayLease
    profile_key: str
    ticket: str
    path: str
    viewer_id: str


class DisplayStatus(IncomingModel):
    profile: str
    supported: bool
    installed: bool
    missing: Annotated[list[str], Field(title="Missing")]
    running: bool
    pid: int | None = None
    display: str | None = None
    socket: str | None = None
    geometry: str
    install_command: str | None = None
    browser: str | None = None
    blocker: str | None = None
    memory_available_mb: int | None = None
    memory_limit_mb: int | None = None
    placement: str = "gateway"
    image_switch: DisplayImageSwitch | None = None
    lease: DisplayLease
    profile_key: str


class DisplayStatusPayload(IncomingModel):
    profile: str
    supported: bool
    installed: bool
    missing: Annotated[list[str], Field(title="Missing")]
    running: bool
    pid: int | None = None
    display: str | None = None
    socket: str | None = None
    geometry: str
    install_command: str | None = None
    browser: str | None = None
    blocker: str | None = None
    memory_available_mb: int | None = None
    memory_limit_mb: int | None = None
    placement: str = "gateway"
    image_switch: DisplayImageSwitch | None = None
    lease: DisplayLease
    profile_key: str


class DisplayStopParams(RequestParams):
    profile: str | None = None
    force: bool | None = None


class DisplayStopResult(IncomingModel):
    profile: str
    supported: bool
    installed: bool
    missing: Annotated[list[str], Field(title="Missing")]
    running: bool
    pid: int | None = None
    display: str | None = None
    socket: str | None = None
    geometry: str
    install_command: str | None = None
    browser: str | None = None
    blocker: str | None = None
    memory_available_mb: int | None = None
    memory_limit_mb: int | None = None
    placement: str = "gateway"
    image_switch: DisplayImageSwitch | None = None
    lease: DisplayLease
    profile_key: str
    stopped: bool


class DisplaySwitchSandboxImageParams(RequestParams):
    profile: str | None = None
    approve: bool = True


class DisplaySwitchSandboxImageResult(IncomingModel):
    profile: str
    supported: bool
    installed: bool
    missing: Annotated[list[str], Field(title="Missing")]
    running: bool
    pid: int | None = None
    display: str | None = None
    socket: str | None = None
    geometry: str
    install_command: str | None = None
    browser: str | None = None
    blocker: str | None = None
    memory_available_mb: int | None = None
    memory_limit_mb: int | None = None
    placement: str = "gateway"
    image_switch: DisplayImageSwitch | None = None
    lease: DisplayLease
    profile_key: str
    docker_image: str


class DisplayThumbnailResult(IncomingModel):
    data_url: str | None = None
    suppressed: str | None = None


class LeaseHolder(RootModel[Literal["agent", "human"]]):
    root: Annotated[Literal["agent", "human"], Field(title="LeaseHolder")]


class DisplayInstallDonePayload(IncomingModel):
    profile_key: str
    code: int
    status: DisplayStatus
