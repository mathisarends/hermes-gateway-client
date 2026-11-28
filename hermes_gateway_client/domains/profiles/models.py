# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import Field

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams


class CanonicalProfilesParams(RequestParams):
    profile: str | None = None
    include_sessions: bool = True


class CapabilityEntry(IncomingModel):
    name: str
    enabled: bool = True


class McpServerEntry(IncomingModel):
    name: str
    enabled: bool = True
    transport: str = "stdio"


class ProfileCanonicalSession(IncomingModel):
    id: str
    resolved_id: str
    root_title: str = ""
    title: str = ""
    preview: str = ""
    started_at: float | int = 0
    last_active: float | int = 0
    message_count: int = 0
    live_message_count: int | None = None


class ProfileCreateReceipt(IncomingModel):
    path: str
    display_path: str
    launch_label: str
    source_label: str
    skills_synced: int | None
    skills_opted_out: bool
    alias_path: str | None
    alias_collision: str | None
    mirrored: dict[str, bool | Literal["shared"]]
    warnings: Annotated[list[str], Field(title="Warnings")]
    cloned_plugins: Annotated[list[str], Field(title="Cloned Plugins")]
    memory_provider: str | None
    channels_left_behind: Annotated[list[str], Field(title="Channels Left Behind")]
    shared_channels: Annotated[list[str], Field(title="Shared Channels")]
    served_now: bool | None


class ProfileMirrored(IncomingModel):
    env: bool = False
    auth: bool | Literal["shared"] = False
    model_inherited: bool = False
    voice: bool = False


class ProfileModelPin(IncomingModel):
    provider: str = ""
    default: str = ""


class ProfileNameParams(RequestParams):
    profile: str | None = None
    name: str | None = None


class ProfileSessionPreview(IncomingModel):
    id: str
    title: str = ""
    preview: str = ""
    started_at: float | int = 0
    last_active: float | int = 0
    message_count: int = 0
    live_message_count: int | None = None


class ProfileWorkerSession(IncomingModel):
    id: str
    source: str = ""
    title: str = ""
    last_active: float | int = 0


class ProfilesConfigureParams(RequestParams):
    profile: str | None = None
    name: str | None = None
    ui_meta: Annotated[dict[str, Any] | None, Field(title="Ui Meta")] = None
    ui_meta_expected_revisions: Annotated[
        dict[str, int] | None, Field(title="Ui Meta Expected Revisions")
    ] = None
    soul: str | None = None
    description: str | None = None
    model: str | None = None
    provider: str | None = None
    confirm_expensive_model: bool | str | None = None
    disabled_skills: Annotated[list[str] | None, Field(title="Disabled Skills")] = None
    enabled_toolsets: Annotated[list[str] | None, Field(title="Enabled Toolsets")] = (
        None
    )
    enabled_mcp_servers: Annotated[
        list[str] | None, Field(title="Enabled Mcp Servers")
    ] = None


class ProfilesCreateParams(RequestParams):
    profile: str | None = None
    name: str
    description: str | None = None
    clone_from: str | None = None
    clone_all: bool | str | None = None
    clone_channels: bool | str | None = None
    no_skills: bool | str | None = None
    no_alias: bool | str | None = None
    soul: str | None = None
    model: str | None = None
    provider: str | None = None
    share_auth: bool | str | None = None
    mirror_credentials: bool | str | None = None
    clone_config: bool | str | None = None
    sync_imports: bool | str | None = None
    report: bool | str | None = None


class ProfilesCreateResult(IncomingModel):
    ok: bool = True
    name: str
    path: str
    soul_written: bool = False
    model_set: bool = False
    mirrored: ProfileMirrored
    warnings: Annotated[list[str], Field(title="Warnings")] = []
    receipt: ProfileCreateReceipt | None = None


class ProfilesGetAssetParams(RequestParams):
    profile: str | None = None
    name: str | None = None
    asset: str | None = None


class ProfilesGetAssetResult(IncomingModel):
    found: bool
    mime: str | None = None
    size: int | None = None
    data: str | None = None


class ProfilesListParams(RequestParams):
    profile: str | None = None
    include_sessions: bool | str | None = None


class ProfilesSetAssetParams(RequestParams):
    profile: str | None = None
    name: str | None = None
    asset: str | None = None
    data: str | None = None
    clear: bool | str | None = None


class ProfilesSetAssetResult(IncomingModel):
    ok: bool = True
    asset: str
    size: int = 0
    removed: int | None = None


class ToolsetEntry(IncomingModel):
    name: str
    enabled: bool = True
    label: str = ""
    description: str = ""
    tool_count: int = 0


class UiMetaConflict(IncomingModel):
    expected: Any = None
    actual: int = 0


class CanonicalProfileRow(IncomingModel):
    name: str
    path: str
    is_default: bool = False
    model: str | None = None
    provider: str | None = None
    description: str = ""
    display_name: str = ""
    skill_count: int = 0
    previous_names: Annotated[list[str] | MISSING, Field(title="Previous Names")] = (
        MISSING
    )
    last_session: ProfileCanonicalSession | None = None
    worker_session: ProfileWorkerSession | None = None
    canonical_session: ProfileCanonicalSession | None = None
    ui_meta_revisions: dict[str, int] | MISSING = MISSING
    ui_meta: Annotated[dict[str, Any] | None, Field(title="Ui Meta")] = None
    has_avatar: bool = False


class CanonicalProfilesResult(IncomingModel):
    profiles: Annotated[list[CanonicalProfileRow], Field(title="Profiles")]
    bot_mode_protocol: bool = True
    install_id: str = ""


class ProfileRow(IncomingModel):
    name: str
    path: str
    is_default: bool = False
    model: str | None = None
    provider: str | None = None
    description: str = ""
    display_name: str = ""
    skill_count: int = 0
    previous_names: Annotated[list[str] | MISSING, Field(title="Previous Names")] = (
        MISSING
    )
    last_session: ProfileSessionPreview | None = None
    worker_session: ProfileWorkerSession | None = None
    canonical_session: ProfileCanonicalSession | None = None
    ui_meta_revisions: dict[str, int] | MISSING = MISSING
    ui_meta: Annotated[dict[str, Any] | None, Field(title="Ui Meta")] = None
    has_avatar: bool = False


class ProfilesConfigureApplied(IncomingModel):
    ui_meta: bool | None = None
    ui_meta_revisions: Annotated[
        dict[str, int] | None, Field(title="Ui Meta Revisions")
    ] = None
    ui_meta_conflicts: Annotated[
        dict[str, UiMetaConflict] | None, Field(title="Ui Meta Conflicts")
    ] = None
    soul: bool | None = None
    description: bool | None = None
    model: bool | None = None
    skills: bool | None = None
    toolsets: bool | None = None
    mcp_servers: bool | None = None


class ProfilesConfigureResult(IncomingModel):
    ok: bool
    applied: ProfilesConfigureApplied
    confirm_required: bool | None = None
    confirm_message: str | None = None


class ProfilesDescribeResult(IncomingModel):
    name: str
    description: str = ""
    soul: str = ""
    model: ProfileModelPin
    skills: Annotated[list[CapabilityEntry] | MISSING, Field(title="Skills")] = MISSING
    toolsets: Annotated[list[ToolsetEntry] | MISSING, Field(title="Toolsets")] = MISSING
    toolsets_pinned: bool = False
    mcp_servers: Annotated[
        list[McpServerEntry] | MISSING, Field(title="Mcp Servers")
    ] = MISSING


class ProfilesListResult(IncomingModel):
    profiles: Annotated[list[ProfileRow] | MISSING, Field(title="Profiles")] = MISSING
    bot_mode_protocol: bool = True
    install_id: str = ""
