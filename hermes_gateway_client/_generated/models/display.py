# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel


class DisplayImageSwitch(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    current_image: Annotated[str, Field(title="Current Image")]
    target_image: Annotated[str, Field(title="Target Image")]
    containers: Annotated[int, Field(title="Containers")]


class DisplayInstallLogPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    profile_key: Annotated[str, Field(title="Profile Key")]
    line: Annotated[str, Field(title="Line")]


class DisplayInstallResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    started: Annotated[bool, Field(title="Started")]
    command: Annotated[str | None, Field(title="Command")] = None
    profile_key: Annotated[str, Field(title="Profile Key")]


class DisplayInstallSudoParams(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile_key: Annotated[str, Field(title="Profile Key")]


class DisplayLease(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    holder: Annotated[Literal["agent", "human"], Field(title="LeaseHolder")]
    viewer_id: Annotated[None, Field(title="Viewer Id")] = None
    viewer_hash: Annotated[str | None, Field(title="Viewer Hash")] = None
    since: Annotated[float, Field(title="Since")]
    epoch: Annotated[int, Field(title="Epoch")]
    reason: Annotated[str, Field(title="Reason")] = ""


class DisplayLeaseAcquireParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    viewer_id: Annotated[str, Field(title="Viewer Id")]
    reason: Annotated[str | None, Field(title="Reason")] = None


class DisplayLeasePayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    profile_key: Annotated[str, Field(title="Profile Key")]
    lease: DisplayLease


class DisplayLeaseReleaseParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    viewer_id: Annotated[str | None, Field(title="Viewer Id")] = None
    force: Annotated[bool | None, Field(title="Force")] = None


class DisplayLeaseResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    lease: DisplayLease


class DisplayObserveParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    viewer_id: Annotated[str | None, Field(title="Viewer Id")] = None


class DisplayObserveResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    profile: Annotated[str, Field(title="Profile")]
    supported: Annotated[bool, Field(title="Supported")]
    installed: Annotated[bool, Field(title="Installed")]
    missing: Annotated[list[str], Field(title="Missing")]
    running: Annotated[bool, Field(title="Running")]
    pid: Annotated[int | None, Field(title="Pid")] = None
    display: Annotated[str | None, Field(title="Display")] = None
    socket: Annotated[str | None, Field(title="Socket")] = None
    geometry: Annotated[str, Field(title="Geometry")]
    install_command: Annotated[str | None, Field(title="Install Command")] = None
    browser: Annotated[str | None, Field(title="Browser")] = None
    blocker: Annotated[str | None, Field(title="Blocker")] = None
    memory_available_mb: Annotated[int | None, Field(title="Memory Available Mb")] = (
        None
    )
    memory_limit_mb: Annotated[int | None, Field(title="Memory Limit Mb")] = None
    placement: Annotated[str, Field(title="Placement")] = "gateway"
    image_switch: DisplayImageSwitch | None = None
    lease: DisplayLease
    profile_key: Annotated[str, Field(title="Profile Key")]
    ticket: Annotated[str, Field(title="Ticket")]
    path: Annotated[str, Field(title="Path")]
    viewer_id: Annotated[str, Field(title="Viewer Id")]


class DisplayStatus(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    profile: Annotated[str, Field(title="Profile")]
    supported: Annotated[bool, Field(title="Supported")]
    installed: Annotated[bool, Field(title="Installed")]
    missing: Annotated[list[str], Field(title="Missing")]
    running: Annotated[bool, Field(title="Running")]
    pid: Annotated[int | None, Field(title="Pid")] = None
    display: Annotated[str | None, Field(title="Display")] = None
    socket: Annotated[str | None, Field(title="Socket")] = None
    geometry: Annotated[str, Field(title="Geometry")]
    install_command: Annotated[str | None, Field(title="Install Command")] = None
    browser: Annotated[str | None, Field(title="Browser")] = None
    blocker: Annotated[str | None, Field(title="Blocker")] = None
    memory_available_mb: Annotated[int | None, Field(title="Memory Available Mb")] = (
        None
    )
    memory_limit_mb: Annotated[int | None, Field(title="Memory Limit Mb")] = None
    placement: Annotated[str, Field(title="Placement")] = "gateway"
    image_switch: DisplayImageSwitch | None = None
    lease: DisplayLease
    profile_key: Annotated[str, Field(title="Profile Key")]


class DisplayStatusPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    profile: Annotated[str, Field(title="Profile")]
    supported: Annotated[bool, Field(title="Supported")]
    installed: Annotated[bool, Field(title="Installed")]
    missing: Annotated[list[str], Field(title="Missing")]
    running: Annotated[bool, Field(title="Running")]
    pid: Annotated[int | None, Field(title="Pid")] = None
    display: Annotated[str | None, Field(title="Display")] = None
    socket: Annotated[str | None, Field(title="Socket")] = None
    geometry: Annotated[str, Field(title="Geometry")]
    install_command: Annotated[str | None, Field(title="Install Command")] = None
    browser: Annotated[str | None, Field(title="Browser")] = None
    blocker: Annotated[str | None, Field(title="Blocker")] = None
    memory_available_mb: Annotated[int | None, Field(title="Memory Available Mb")] = (
        None
    )
    memory_limit_mb: Annotated[int | None, Field(title="Memory Limit Mb")] = None
    placement: Annotated[str, Field(title="Placement")] = "gateway"
    image_switch: DisplayImageSwitch | None = None
    lease: DisplayLease
    profile_key: Annotated[str, Field(title="Profile Key")]


class DisplayStopParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    force: Annotated[bool | None, Field(title="Force")] = None


class DisplayStopResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    profile: Annotated[str, Field(title="Profile")]
    supported: Annotated[bool, Field(title="Supported")]
    installed: Annotated[bool, Field(title="Installed")]
    missing: Annotated[list[str], Field(title="Missing")]
    running: Annotated[bool, Field(title="Running")]
    pid: Annotated[int | None, Field(title="Pid")] = None
    display: Annotated[str | None, Field(title="Display")] = None
    socket: Annotated[str | None, Field(title="Socket")] = None
    geometry: Annotated[str, Field(title="Geometry")]
    install_command: Annotated[str | None, Field(title="Install Command")] = None
    browser: Annotated[str | None, Field(title="Browser")] = None
    blocker: Annotated[str | None, Field(title="Blocker")] = None
    memory_available_mb: Annotated[int | None, Field(title="Memory Available Mb")] = (
        None
    )
    memory_limit_mb: Annotated[int | None, Field(title="Memory Limit Mb")] = None
    placement: Annotated[str, Field(title="Placement")] = "gateway"
    image_switch: DisplayImageSwitch | None = None
    lease: DisplayLease
    profile_key: Annotated[str, Field(title="Profile Key")]
    stopped: Annotated[bool, Field(title="Stopped")]


class DisplaySwitchSandboxImageParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    approve: Annotated[bool, Field(title="Approve")] = True


class DisplaySwitchSandboxImageResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    profile: Annotated[str, Field(title="Profile")]
    supported: Annotated[bool, Field(title="Supported")]
    installed: Annotated[bool, Field(title="Installed")]
    missing: Annotated[list[str], Field(title="Missing")]
    running: Annotated[bool, Field(title="Running")]
    pid: Annotated[int | None, Field(title="Pid")] = None
    display: Annotated[str | None, Field(title="Display")] = None
    socket: Annotated[str | None, Field(title="Socket")] = None
    geometry: Annotated[str, Field(title="Geometry")]
    install_command: Annotated[str | None, Field(title="Install Command")] = None
    browser: Annotated[str | None, Field(title="Browser")] = None
    blocker: Annotated[str | None, Field(title="Blocker")] = None
    memory_available_mb: Annotated[int | None, Field(title="Memory Available Mb")] = (
        None
    )
    memory_limit_mb: Annotated[int | None, Field(title="Memory Limit Mb")] = None
    placement: Annotated[str, Field(title="Placement")] = "gateway"
    image_switch: DisplayImageSwitch | None = None
    lease: DisplayLease
    profile_key: Annotated[str, Field(title="Profile Key")]
    docker_image: Annotated[str, Field(title="Docker Image")]


class DisplayThumbnailResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    data_url: Annotated[str | None, Field(title="Data Url")] = None
    suppressed: Annotated[str | None, Field(title="Suppressed")] = None


class LeaseHolder(RootModel[Literal["agent", "human"]]):
    root: Annotated[Literal["agent", "human"], Field(title="LeaseHolder")]


class DisplayInstallDonePayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    profile_key: Annotated[str, Field(title="Profile Key")]
    code: Annotated[int, Field(title="Code")]
    status: DisplayStatus
