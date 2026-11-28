# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from ._missing import MISSING


class CanonicalProfilesParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    include_sessions: Annotated[bool, Field(title="Include Sessions")] = True


class CapabilityEntry(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    enabled: Annotated[bool, Field(title="Enabled")] = True


class McpServerEntry(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    enabled: Annotated[bool, Field(title="Enabled")] = True
    transport: Annotated[str, Field(title="Transport")] = "stdio"


class ProfileCanonicalSession(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    resolved_id: Annotated[str, Field(title="Resolved Id")]
    root_title: Annotated[str, Field(title="Root Title")] = ""
    title: Annotated[str, Field(title="Title")] = ""
    preview: Annotated[str, Field(title="Preview")] = ""
    started_at: Annotated[float | int, Field(title="Started At")] = 0
    last_active: Annotated[float | int, Field(title="Last Active")] = 0
    message_count: Annotated[int, Field(title="Message Count")] = 0
    live_message_count: Annotated[int | None, Field(title="Live Message Count")] = None


class ProfileCreateReceipt(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    path: Annotated[str, Field(title="Path")]
    display_path: Annotated[str, Field(title="Display Path")]
    launch_label: Annotated[str, Field(title="Launch Label")]
    source_label: Annotated[str, Field(title="Source Label")]
    skills_synced: Annotated[int | None, Field(title="Skills Synced")]
    skills_opted_out: Annotated[bool, Field(title="Skills Opted Out")]
    alias_path: Annotated[str | None, Field(title="Alias Path")]
    alias_collision: Annotated[str | None, Field(title="Alias Collision")]
    mirrored: Annotated[dict[str, bool | Literal["shared"]], Field(title="Mirrored")]
    warnings: Annotated[list[str], Field(title="Warnings")]
    cloned_plugins: Annotated[list[str], Field(title="Cloned Plugins")]
    memory_provider: Annotated[str | None, Field(title="Memory Provider")]
    channels_left_behind: Annotated[list[str], Field(title="Channels Left Behind")]
    shared_channels: Annotated[list[str], Field(title="Shared Channels")]
    served_now: Annotated[bool | None, Field(title="Served Now")]


class ProfileMirrored(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    env: Annotated[bool, Field(title="Env")] = False
    auth: Annotated[bool | Literal["shared"], Field(title="Auth")] = False
    model_inherited: Annotated[bool, Field(title="Model Inherited")] = False
    voice: Annotated[bool, Field(title="Voice")] = False


class ProfileModelPin(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    provider: Annotated[str, Field(title="Provider")] = ""
    default: Annotated[str, Field(title="Default")] = ""


class ProfileNameParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str | None, Field(title="Name")] = None


class ProfileSessionPreview(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    title: Annotated[str, Field(title="Title")] = ""
    preview: Annotated[str, Field(title="Preview")] = ""
    started_at: Annotated[float | int, Field(title="Started At")] = 0
    last_active: Annotated[float | int, Field(title="Last Active")] = 0
    message_count: Annotated[int, Field(title="Message Count")] = 0
    live_message_count: Annotated[int | None, Field(title="Live Message Count")] = None


class ProfileWorkerSession(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    source: Annotated[str, Field(title="Source")] = ""
    title: Annotated[str, Field(title="Title")] = ""
    last_active: Annotated[float | int, Field(title="Last Active")] = 0


class ProfilesConfigureParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str | None, Field(title="Name")] = None
    ui_meta: Annotated[dict[str, Any] | None, Field(title="Ui Meta")] = None
    ui_meta_expected_revisions: Annotated[
        dict[str, int] | None, Field(title="Ui Meta Expected Revisions")
    ] = None
    soul: Annotated[str | None, Field(title="Soul")] = None
    description: Annotated[str | None, Field(title="Description")] = None
    model: Annotated[str | None, Field(title="Model")] = None
    provider: Annotated[str | None, Field(title="Provider")] = None
    confirm_expensive_model: Annotated[
        bool | str | None, Field(title="Confirm Expensive Model")
    ] = None
    disabled_skills: Annotated[list[str] | None, Field(title="Disabled Skills")] = None
    enabled_toolsets: Annotated[list[str] | None, Field(title="Enabled Toolsets")] = (
        None
    )
    enabled_mcp_servers: Annotated[
        list[str] | None, Field(title="Enabled Mcp Servers")
    ] = None


class ProfilesCreateParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str, Field(title="Name")]
    description: Annotated[str | None, Field(title="Description")] = None
    clone_from: Annotated[str | None, Field(title="Clone From")] = None
    clone_all: Annotated[bool | str | None, Field(title="Clone All")] = None
    clone_channels: Annotated[bool | str | None, Field(title="Clone Channels")] = None
    no_skills: Annotated[bool | str | None, Field(title="No Skills")] = None
    no_alias: Annotated[bool | str | None, Field(title="No Alias")] = None
    soul: Annotated[str | None, Field(title="Soul")] = None
    model: Annotated[str | None, Field(title="Model")] = None
    provider: Annotated[str | None, Field(title="Provider")] = None
    share_auth: Annotated[bool | str | None, Field(title="Share Auth")] = None
    mirror_credentials: Annotated[
        bool | str | None, Field(title="Mirror Credentials")
    ] = None
    clone_config: Annotated[bool | str | None, Field(title="Clone Config")] = None
    sync_imports: Annotated[bool | str | None, Field(title="Sync Imports")] = None
    report: Annotated[bool | str | None, Field(title="Report")] = None


class ProfilesCreateResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")] = True
    name: Annotated[str, Field(title="Name")]
    path: Annotated[str, Field(title="Path")]
    soul_written: Annotated[bool, Field(title="Soul Written")] = False
    model_set: Annotated[bool, Field(title="Model Set")] = False
    mirrored: ProfileMirrored
    warnings: Annotated[list[str], Field(title="Warnings")] = []
    receipt: ProfileCreateReceipt | None = None


class ProfilesGetAssetParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str | None, Field(title="Name")] = None
    asset: Annotated[str | None, Field(title="Asset")] = None


class ProfilesGetAssetResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    found: Annotated[bool, Field(title="Found")]
    mime: Annotated[str | None, Field(title="Mime")] = None
    size: Annotated[int | None, Field(title="Size")] = None
    data: Annotated[str | None, Field(title="Data")] = None


class ProfilesListParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    include_sessions: Annotated[bool | str | None, Field(title="Include Sessions")] = (
        None
    )


class ProfilesSetAssetParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str | None, Field(title="Name")] = None
    asset: Annotated[str | None, Field(title="Asset")] = None
    data: Annotated[str | None, Field(title="Data")] = None
    clear: Annotated[bool | str | None, Field(title="Clear")] = None


class ProfilesSetAssetResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")] = True
    asset: Annotated[str, Field(title="Asset")]
    size: Annotated[int, Field(title="Size")] = 0
    removed: Annotated[int | None, Field(title="Removed")] = None


class ToolsetEntry(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    enabled: Annotated[bool, Field(title="Enabled")] = True
    label: Annotated[str, Field(title="Label")] = ""
    description: Annotated[str, Field(title="Description")] = ""
    tool_count: Annotated[int, Field(title="Tool Count")] = 0


class UiMetaConflict(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    expected: Annotated[Any, Field(title="Expected")] = None
    actual: Annotated[int, Field(title="Actual")] = 0


class CanonicalProfileRow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    path: Annotated[str, Field(title="Path")]
    is_default: Annotated[bool, Field(title="Is Default")] = False
    model: Annotated[str | None, Field(title="Model")] = None
    provider: Annotated[str | None, Field(title="Provider")] = None
    description: Annotated[str, Field(title="Description")] = ""
    display_name: Annotated[str, Field(title="Display Name")] = ""
    skill_count: Annotated[int, Field(title="Skill Count")] = 0
    previous_names: Annotated[list[str] | MISSING, Field(title="Previous Names")] = (
        MISSING
    )
    last_session: ProfileCanonicalSession | None = None
    worker_session: ProfileWorkerSession | None = None
    canonical_session: ProfileCanonicalSession | None = None
    ui_meta_revisions: Annotated[
        dict[str, int] | MISSING, Field(title="Ui Meta Revisions")
    ] = MISSING
    ui_meta: Annotated[dict[str, Any] | None, Field(title="Ui Meta")] = None
    has_avatar: Annotated[bool, Field(title="Has Avatar")] = False


class CanonicalProfilesResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    profiles: Annotated[list[CanonicalProfileRow], Field(title="Profiles")]
    bot_mode_protocol: Annotated[bool, Field(title="Bot Mode Protocol")] = True
    install_id: Annotated[str, Field(title="Install Id")] = ""


class ProfileRow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    path: Annotated[str, Field(title="Path")]
    is_default: Annotated[bool, Field(title="Is Default")] = False
    model: Annotated[str | None, Field(title="Model")] = None
    provider: Annotated[str | None, Field(title="Provider")] = None
    description: Annotated[str, Field(title="Description")] = ""
    display_name: Annotated[str, Field(title="Display Name")] = ""
    skill_count: Annotated[int, Field(title="Skill Count")] = 0
    previous_names: Annotated[list[str] | MISSING, Field(title="Previous Names")] = (
        MISSING
    )
    last_session: ProfileSessionPreview | None = None
    worker_session: ProfileWorkerSession | None = None
    canonical_session: ProfileCanonicalSession | None = None
    ui_meta_revisions: Annotated[
        dict[str, int] | MISSING, Field(title="Ui Meta Revisions")
    ] = MISSING
    ui_meta: Annotated[dict[str, Any] | None, Field(title="Ui Meta")] = None
    has_avatar: Annotated[bool, Field(title="Has Avatar")] = False


class ProfilesConfigureApplied(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ui_meta: Annotated[bool | None, Field(title="Ui Meta")] = None
    ui_meta_revisions: Annotated[
        dict[str, int] | None, Field(title="Ui Meta Revisions")
    ] = None
    ui_meta_conflicts: Annotated[
        dict[str, UiMetaConflict] | None, Field(title="Ui Meta Conflicts")
    ] = None
    soul: Annotated[bool | None, Field(title="Soul")] = None
    description: Annotated[bool | None, Field(title="Description")] = None
    model: Annotated[bool | None, Field(title="Model")] = None
    skills: Annotated[bool | None, Field(title="Skills")] = None
    toolsets: Annotated[bool | None, Field(title="Toolsets")] = None
    mcp_servers: Annotated[bool | None, Field(title="Mcp Servers")] = None


class ProfilesConfigureResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    applied: ProfilesConfigureApplied
    confirm_required: Annotated[bool | None, Field(title="Confirm Required")] = None
    confirm_message: Annotated[str | None, Field(title="Confirm Message")] = None


class ProfilesDescribeResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    description: Annotated[str, Field(title="Description")] = ""
    soul: Annotated[str, Field(title="Soul")] = ""
    model: ProfileModelPin
    skills: Annotated[list[CapabilityEntry] | MISSING, Field(title="Skills")] = MISSING
    toolsets: Annotated[list[ToolsetEntry] | MISSING, Field(title="Toolsets")] = MISSING
    toolsets_pinned: Annotated[bool, Field(title="Toolsets Pinned")] = False
    mcp_servers: Annotated[
        list[McpServerEntry] | MISSING, Field(title="Mcp Servers")
    ] = MISSING


class ProfilesListResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    profiles: Annotated[list[ProfileRow] | MISSING, Field(title="Profiles")] = MISSING
    bot_mode_protocol: Annotated[bool, Field(title="Bot Mode Protocol")] = True
    install_id: Annotated[str, Field(title="Install Id")] = ""
