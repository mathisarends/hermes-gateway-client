# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams


class ActiveIdResult(IncomingModel):
    active_id: str | None = None


class DiscoveredRepo(IncomingModel):
    root: str
    label: str = ""
    sessions: int = 0
    last_active: float = 0.0


class ProjectFolder(IncomingModel):
    path: str
    label: str | None = None
    is_primary: bool = False
    added_at: int | None = None


class ProjectFolderParams(RequestParams):
    profile: str | None = None
    id: str
    path: str


class ProjectIdParams(RequestParams):
    profile: str | None = None
    id: str


class ProjectInfo(IncomingModel):
    id: str
    slug: str
    name: str
    description: str | None = None
    icon: str | None = None
    color: str | None = None
    board_slug: str | None = None
    primary_path: str | None = None
    archived: bool = False
    created_at: int
    folders: Annotated[list[ProjectFolder] | MISSING, Field(title="Folders")] = MISSING


class ProjectResult(IncomingModel):
    project: ProjectInfo


class ProjectTreeSession(IncomingModel):
    id: str
    title: str | None = None
    preview: str | None = None
    source: str | None = None
    model: str | None = None
    started_at: float | None = None
    ended_at: float | None = None
    last_active: float | None = None
    message_count: int = 0
    tool_call_count: int = 0
    input_tokens: int = 0
    output_tokens: int = 0
    is_active: bool = False
    cwd: str | None = None
    git_branch: str | None = None
    git_repo_root: str | None = None
    parent_session_id: str | None = None
    pinned: bool | None = None
    unread: bool | None = None
    archived: bool | None = None
    actual_cost_usd: float | None = None
    estimated_cost_usd: float | None = None
    handoff_platform: str | None = None
    handoff_state: str | None = None
    field_lineage_root_id: Annotated[
        str | None, Field(alias="_lineage_root_id", title="Lineage Root Id")
    ] = None
    field_lineage_ids: Annotated[
        list[str] | None, Field(alias="_lineage_ids", title="Lineage Ids")
    ] = None
    continuation_kind: str | None = None
    profile: str | None = None


class ProjectsAddFolderParams(RequestParams):
    profile: str | None = None
    id: str
    path: str
    label: str | None = None
    is_primary: bool = False


class ProjectsArchiveParams(RequestParams):
    profile: str | None = None
    id: str
    restore: bool = False


class ProjectsCreateParams(RequestParams):
    profile: str | None = None
    name: str
    folders: Annotated[list[str] | None, Field(title="Folders")] = None
    slug: str | None = None
    primary_path: str | None = None
    description: str | None = None
    icon: str | None = None
    color: str | None = None
    board_slug: str | None = None
    use: bool = False


class ProjectsDiscoverReposParams(RequestParams):
    profile: str | None = None
    scan: bool = False


class ProjectsForCwdParams(RequestParams):
    profile: str | None = None
    cwd: str | None = None


class ProjectsForCwdResult(IncomingModel):
    project: ProjectInfo | None = None
    cwd: str
    branch: str = ""


class ProjectsPayload(IncomingModel):
    projects: Annotated[list[ProjectInfo], Field(title="Projects")]
    active_id: str | None = None


class ProjectsProjectSessionsParams(RequestParams):
    profile: str | None = None
    project_id: str
    session_limit: int | None = None


class ProjectsSetActiveParams(RequestParams):
    profile: str | None = None
    id: str | None = None


class ProjectsTreeParams(RequestParams):
    profile: str | None = None
    preview_limit: int | None = None
    session_limit: int | None = None


class ProjectsUpdateParams(RequestParams):
    profile: str | None = None
    id: str
    name: str | None = None
    description: str | None = None
    icon: str | None = None
    color: str | None = None
    board_slug: str | None = None


class RecordRepoItem(BaseModel):
    model_config = ConfigDict(extra="forbid")
    root: str
    label: str | None = None


class RepoDiscoveryPolicy(IncomingModel):
    enabled: bool
    roots: Annotated[list[str], Field(title="Roots")]
    exclude_paths: Annotated[list[str], Field(title="Exclude Paths")]


class RepoDiscoveryPolicyParams(BaseModel):
    model_config = ConfigDict(extra="forbid")
    enabled: bool | None = None
    roots: Annotated[list[str] | None, Field(title="Roots")] = None
    exclude_paths: Annotated[list[str] | None, Field(title="Exclude Paths")] = None
    repo_scan_enabled: bool | None = None
    repo_scan_roots: Annotated[list[str] | None, Field(title="Repo Scan Roots")] = None
    repo_scan_exclude_paths: Annotated[
        list[str] | None, Field(title="Repo Scan Exclude Paths")
    ] = None


class OptionalProjectResult(IncomingModel):
    project: ProjectInfo | None = None


class ProjectTreeLane(IncomingModel):
    id: str
    label: str
    path: str | None = None
    isMain: bool = False
    isKanban: bool = False
    isGit: bool = True
    sessions: Annotated[list[ProjectTreeSession] | MISSING, Field(title="Sessions")] = (
        MISSING
    )


class ProjectTreeRepo(IncomingModel):
    id: str
    label: str
    path: str | None = None
    groups: Annotated[list[ProjectTreeLane] | MISSING, Field(title="Groups")] = MISSING
    sessionCount: int = 0


class ProjectsDiscoverReposResult(IncomingModel):
    repos: Annotated[list[DiscoveredRepo], Field(title="Repos")]
    discovery_policy: RepoDiscoveryPolicy | None = None


class ProjectsRecordReposParams(RequestParams):
    profile: str | None = None
    repos: Annotated[list[RecordRepoItem | str] | None, Field(title="Repos")] = None
    discovery_policy: RepoDiscoveryPolicyParams | None = None


class ProjectsRecordReposResult(IncomingModel):
    repos: Annotated[list[DiscoveredRepo], Field(title="Repos")]
    discovery_policy: RepoDiscoveryPolicy | None = None
    accepted: bool


class ProjectTreeNode(IncomingModel):
    id: str
    label: str
    path: str | None = None
    color: str | None = None
    icon: str | None = None
    isAuto: bool = False
    isNoProject: bool = False
    sessionCount: int = 0
    lastActive: float = 0.0
    totalTokens: int = 0
    totalCostUsd: float = 0.0
    repos: Annotated[list[ProjectTreeRepo] | MISSING, Field(title="Repos")] = MISSING
    previewSessions: Annotated[
        list[ProjectTreeSession] | MISSING, Field(title="Previewsessions")
    ] = MISSING
    sessionIds: Annotated[list[str] | MISSING, Field(title="Sessionids")] = MISSING


class ProjectsProjectSessionsResult(IncomingModel):
    project: ProjectTreeNode | None = None


class ProjectsTreeResult(IncomingModel):
    projects: Annotated[list[ProjectTreeNode], Field(title="Projects")]
    active_id: str | None = None
    scoped_session_ids: Annotated[
        list[str] | MISSING, Field(title="Scoped Session Ids")
    ] = MISSING
