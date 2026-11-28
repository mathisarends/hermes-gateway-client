# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from ._missing import MISSING


class ActiveIdResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    active_id: Annotated[str | None, Field(title="Active Id")] = None


class DiscoveredRepo(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    root: Annotated[str, Field(title="Root")]
    label: Annotated[str, Field(title="Label")] = ""
    sessions: Annotated[int, Field(title="Sessions")] = 0
    last_active: Annotated[float, Field(title="Last Active")] = 0.0


class ProjectFolder(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    path: Annotated[str, Field(title="Path")]
    label: Annotated[str | None, Field(title="Label")] = None
    is_primary: Annotated[bool, Field(title="Is Primary")] = False
    added_at: Annotated[int | None, Field(title="Added At")] = None


class ProjectFolderParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    id: Annotated[str, Field(title="Id")]
    path: Annotated[str, Field(title="Path")]


class ProjectIdParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    id: Annotated[str, Field(title="Id")]


class ProjectInfo(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    slug: Annotated[str, Field(title="Slug")]
    name: Annotated[str, Field(title="Name")]
    description: Annotated[str | None, Field(title="Description")] = None
    icon: Annotated[str | None, Field(title="Icon")] = None
    color: Annotated[str | None, Field(title="Color")] = None
    board_slug: Annotated[str | None, Field(title="Board Slug")] = None
    primary_path: Annotated[str | None, Field(title="Primary Path")] = None
    archived: Annotated[bool, Field(title="Archived")] = False
    created_at: Annotated[int, Field(title="Created At")]
    folders: Annotated[list[ProjectFolder] | MISSING, Field(title="Folders")] = MISSING


class ProjectResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    project: ProjectInfo


class ProjectTreeSession(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    title: Annotated[str | None, Field(title="Title")] = None
    preview: Annotated[str | None, Field(title="Preview")] = None
    source: Annotated[str | None, Field(title="Source")] = None
    model: Annotated[str | None, Field(title="Model")] = None
    started_at: Annotated[float | None, Field(title="Started At")] = None
    ended_at: Annotated[float | None, Field(title="Ended At")] = None
    last_active: Annotated[float | None, Field(title="Last Active")] = None
    message_count: Annotated[int, Field(title="Message Count")] = 0
    tool_call_count: Annotated[int, Field(title="Tool Call Count")] = 0
    input_tokens: Annotated[int, Field(title="Input Tokens")] = 0
    output_tokens: Annotated[int, Field(title="Output Tokens")] = 0
    is_active: Annotated[bool, Field(title="Is Active")] = False
    cwd: Annotated[str | None, Field(title="Cwd")] = None
    git_branch: Annotated[str | None, Field(title="Git Branch")] = None
    git_repo_root: Annotated[str | None, Field(title="Git Repo Root")] = None
    parent_session_id: Annotated[str | None, Field(title="Parent Session Id")] = None
    pinned: Annotated[bool | None, Field(title="Pinned")] = None
    unread: Annotated[bool | None, Field(title="Unread")] = None
    archived: Annotated[bool | None, Field(title="Archived")] = None
    actual_cost_usd: Annotated[float | None, Field(title="Actual Cost Usd")] = None
    estimated_cost_usd: Annotated[float | None, Field(title="Estimated Cost Usd")] = (
        None
    )
    handoff_platform: Annotated[str | None, Field(title="Handoff Platform")] = None
    handoff_state: Annotated[str | None, Field(title="Handoff State")] = None
    field_lineage_root_id: Annotated[
        str | None, Field(alias="_lineage_root_id", title="Lineage Root Id")
    ] = None
    field_lineage_ids: Annotated[
        list[str] | None, Field(alias="_lineage_ids", title="Lineage Ids")
    ] = None
    continuation_kind: Annotated[str | None, Field(title="Continuation Kind")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class ProjectsAddFolderParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    id: Annotated[str, Field(title="Id")]
    path: Annotated[str, Field(title="Path")]
    label: Annotated[str | None, Field(title="Label")] = None
    is_primary: Annotated[bool, Field(title="Is Primary")] = False


class ProjectsArchiveParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    id: Annotated[str, Field(title="Id")]
    restore: Annotated[bool, Field(title="Restore")] = False


class ProjectsCreateParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str, Field(title="Name")]
    folders: Annotated[list[str] | None, Field(title="Folders")] = None
    slug: Annotated[str | None, Field(title="Slug")] = None
    primary_path: Annotated[str | None, Field(title="Primary Path")] = None
    description: Annotated[str | None, Field(title="Description")] = None
    icon: Annotated[str | None, Field(title="Icon")] = None
    color: Annotated[str | None, Field(title="Color")] = None
    board_slug: Annotated[str | None, Field(title="Board Slug")] = None
    use: Annotated[bool, Field(title="Use")] = False


class ProjectsDiscoverReposParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    scan: Annotated[bool, Field(title="Scan")] = False


class ProjectsForCwdParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    cwd: Annotated[str | None, Field(title="Cwd")] = None


class ProjectsForCwdResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    project: ProjectInfo | None = None
    cwd: Annotated[str, Field(title="Cwd")]
    branch: Annotated[str, Field(title="Branch")] = ""


class ProjectsPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    projects: Annotated[list[ProjectInfo], Field(title="Projects")]
    active_id: Annotated[str | None, Field(title="Active Id")] = None


class ProjectsProjectSessionsParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    project_id: Annotated[str, Field(title="Project Id")]
    session_limit: Annotated[int | None, Field(title="Session Limit")] = None


class ProjectsSetActiveParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    id: Annotated[str | None, Field(title="Id")] = None


class ProjectsTreeParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    preview_limit: Annotated[int | None, Field(title="Preview Limit")] = None
    session_limit: Annotated[int | None, Field(title="Session Limit")] = None


class ProjectsUpdateParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    id: Annotated[str, Field(title="Id")]
    name: Annotated[str | None, Field(title="Name")] = None
    description: Annotated[str | None, Field(title="Description")] = None
    icon: Annotated[str | None, Field(title="Icon")] = None
    color: Annotated[str | None, Field(title="Color")] = None
    board_slug: Annotated[str | None, Field(title="Board Slug")] = None


class RecordRepoItem(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    root: Annotated[str, Field(title="Root")]
    label: Annotated[str | None, Field(title="Label")] = None


class RepoDiscoveryPolicy(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    enabled: Annotated[bool, Field(title="Enabled")]
    roots: Annotated[list[str], Field(title="Roots")]
    exclude_paths: Annotated[list[str], Field(title="Exclude Paths")]


class RepoDiscoveryPolicyParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    enabled: Annotated[bool | None, Field(title="Enabled")] = None
    roots: Annotated[list[str] | None, Field(title="Roots")] = None
    exclude_paths: Annotated[list[str] | None, Field(title="Exclude Paths")] = None
    repo_scan_enabled: Annotated[bool | None, Field(title="Repo Scan Enabled")] = None
    repo_scan_roots: Annotated[list[str] | None, Field(title="Repo Scan Roots")] = None
    repo_scan_exclude_paths: Annotated[
        list[str] | None, Field(title="Repo Scan Exclude Paths")
    ] = None


class OptionalProjectResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    project: ProjectInfo | None = None


class ProjectTreeLane(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    label: Annotated[str, Field(title="Label")]
    path: Annotated[str | None, Field(title="Path")] = None
    isMain: Annotated[bool, Field(title="Ismain")] = False
    isKanban: Annotated[bool, Field(title="Iskanban")] = False
    isGit: Annotated[bool, Field(title="Isgit")] = True
    sessions: Annotated[list[ProjectTreeSession] | MISSING, Field(title="Sessions")] = (
        MISSING
    )


class ProjectTreeRepo(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    label: Annotated[str, Field(title="Label")]
    path: Annotated[str | None, Field(title="Path")] = None
    groups: Annotated[list[ProjectTreeLane] | MISSING, Field(title="Groups")] = MISSING
    sessionCount: Annotated[int, Field(title="Sessioncount")] = 0


class ProjectsDiscoverReposResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    repos: Annotated[list[DiscoveredRepo], Field(title="Repos")]
    discovery_policy: RepoDiscoveryPolicy | None = None


class ProjectsRecordReposParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    repos: Annotated[list[RecordRepoItem | str] | None, Field(title="Repos")] = None
    discovery_policy: RepoDiscoveryPolicyParams | None = None


class ProjectsRecordReposResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    repos: Annotated[list[DiscoveredRepo], Field(title="Repos")]
    discovery_policy: RepoDiscoveryPolicy | None = None
    accepted: Annotated[bool, Field(title="Accepted")]


class ProjectTreeNode(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    label: Annotated[str, Field(title="Label")]
    path: Annotated[str | None, Field(title="Path")] = None
    color: Annotated[str | None, Field(title="Color")] = None
    icon: Annotated[str | None, Field(title="Icon")] = None
    isAuto: Annotated[bool, Field(title="Isauto")] = False
    isNoProject: Annotated[bool, Field(title="Isnoproject")] = False
    sessionCount: Annotated[int, Field(title="Sessioncount")] = 0
    lastActive: Annotated[float, Field(title="Lastactive")] = 0.0
    totalTokens: Annotated[int, Field(title="Totaltokens")] = 0
    totalCostUsd: Annotated[float, Field(title="Totalcostusd")] = 0.0
    repos: Annotated[list[ProjectTreeRepo] | MISSING, Field(title="Repos")] = MISSING
    previewSessions: Annotated[
        list[ProjectTreeSession] | MISSING, Field(title="Previewsessions")
    ] = MISSING
    sessionIds: Annotated[list[str] | MISSING, Field(title="Sessionids")] = MISSING


class ProjectsProjectSessionsResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    project: ProjectTreeNode | None = None


class ProjectsTreeResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    projects: Annotated[list[ProjectTreeNode], Field(title="Projects")]
    active_id: Annotated[str | None, Field(title="Active Id")] = None
    scoped_session_ids: Annotated[
        list[str] | MISSING, Field(title="Scoped Session Ids")
    ] = MISSING
