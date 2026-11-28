# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

import builtins
from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    ActiveIdResult,
    OptionalProjectResult,
    ProjectFolderParams,
    ProjectIdParams,
    ProjectResult,
    ProjectsAddFolderParams,
    ProjectsArchiveParams,
    ProjectsCreateParams,
    ProjectsDiscoverReposParams,
    ProjectsDiscoverReposResult,
    ProjectsForCwdParams,
    ProjectsForCwdResult,
    ProjectsPayload,
    ProjectsProjectSessionsParams,
    ProjectsProjectSessionsResult,
    ProjectsRecordReposParams,
    ProjectsRecordReposResult,
    ProjectsSetActiveParams,
    ProjectsTreeParams,
    ProjectsTreeResult,
    ProjectsUpdateParams,
    RecordRepoItem,
    RepoDiscoveryPolicyParams,
)


class ProjectsCommand(StrEnum):
    ADD_FOLDER = "projects.add_folder"
    ARCHIVE = "projects.archive"
    CREATE = "projects.create"
    DELETE = "projects.delete"
    DISCOVER_REPOS = "projects.discover_repos"
    FOR_CWD = "projects.for_cwd"
    GET = "projects.get"
    LIST = "projects.list"
    PROJECT_SESSIONS = "projects.project_sessions"
    RECORD_REPOS = "projects.record_repos"
    REMOVE_FOLDER = "projects.remove_folder"
    SET_ACTIVE = "projects.set_active"
    SET_PRIMARY = "projects.set_primary"
    TREE = "projects.tree"
    UPDATE = "projects.update"


class ProjectsApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def add_folder(
        self,
        *,
        id: str,
        path: str,
        profile: str | None | MISSING = MISSING,
        label: str | None | MISSING = MISSING,
        is_primary: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProjectResult:
        """Attach a folder to a project (optionally as its primary path)."""
        rpc_reply = await self._executor.execute(
            method=ProjectsCommand.ADD_FOLDER,
            params=ProjectsAddFolderParams.from_fields(
                id=id, path=path, profile=profile, label=label, is_primary=is_primary
            ),
            timeout=timeout,
        )
        return decode_result(ProjectResult, rpc_reply)

    async def archive(
        self,
        *,
        id: str,
        profile: str | None | MISSING = MISSING,
        restore: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProjectsPayload:
        """Archive (or with ``restore`` un-archive) a project; answers the full
        listing."""
        rpc_reply = await self._executor.execute(
            method=ProjectsCommand.ARCHIVE,
            params=ProjectsArchiveParams.from_fields(
                id=id, profile=profile, restore=restore
            ),
            timeout=timeout,
        )
        return decode_result(ProjectsPayload, rpc_reply)

    async def create(
        self,
        *,
        name: str,
        profile: str | None | MISSING = MISSING,
        folders: builtins.list[str] | None | MISSING = MISSING,
        slug: str | None | MISSING = MISSING,
        primary_path: str | None | MISSING = MISSING,
        description: str | None | MISSING = MISSING,
        icon: str | None | MISSING = MISSING,
        color: str | None | MISSING = MISSING,
        board_slug: str | None | MISSING = MISSING,
        use: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> OptionalProjectResult:
        """Create a project from a name + folders; duplicate primary paths are
        refused (5063)."""
        rpc_reply = await self._executor.execute(
            method=ProjectsCommand.CREATE,
            params=ProjectsCreateParams.from_fields(
                name=name,
                profile=profile,
                folders=folders,
                slug=slug,
                primary_path=primary_path,
                description=description,
                icon=icon,
                color=color,
                board_slug=board_slug,
                use=use,
            ),
            timeout=timeout,
        )
        return decode_result(OptionalProjectResult, rpc_reply)

    async def delete(
        self, *, id: str, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> ProjectsPayload:
        """Delete a project and its folders; answers the full listing."""
        rpc_reply = await self._executor.execute(
            method=ProjectsCommand.DELETE,
            params=ProjectIdParams.from_fields(id=id, profile=profile),
            timeout=timeout,
        )
        return decode_result(ProjectsPayload, rpc_reply)

    async def discover_repos(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        scan: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProjectsDiscoverReposResult:
        """Repos for the desktop overview: scanned-from-disk (cached) ∪ session-
        derived."""
        rpc_reply = await self._executor.execute(
            method=ProjectsCommand.DISCOVER_REPOS,
            params=ProjectsDiscoverReposParams.from_fields(profile=profile, scan=scan),
            timeout=timeout,
        )
        return decode_result(ProjectsDiscoverReposResult, rpc_reply)

    async def for_cwd(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        cwd: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProjectsForCwdResult:
        """Which project (if any) owns a directory, plus the resolved cwd and its
        git branch."""
        rpc_reply = await self._executor.execute(
            method=ProjectsCommand.FOR_CWD,
            params=ProjectsForCwdParams.from_fields(profile=profile, cwd=cwd),
            timeout=timeout,
        )
        return decode_result(ProjectsForCwdResult, rpc_reply)

    async def get(
        self, *, id: str, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> ProjectResult:
        """One stored project with its folders."""
        rpc_reply = await self._executor.execute(
            method=ProjectsCommand.GET,
            params=ProjectIdParams.from_fields(id=id, profile=profile),
            timeout=timeout,
        )
        return decode_result(ProjectResult, rpc_reply)

    async def list(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> ProjectsPayload:
        """Every project of the profile (archived included) plus which one is
        active."""
        rpc_reply = await self._executor.execute(
            method=ProjectsCommand.LIST,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(ProjectsPayload, rpc_reply)

    async def project_sessions(
        self,
        *,
        project_id: str,
        profile: str | None | MISSING = MISSING,
        session_limit: int | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProjectsProjectSessionsResult:
        """Fully hydrated lanes for one project, from the same grouping as
        projects.tree."""
        rpc_reply = await self._executor.execute(
            method=ProjectsCommand.PROJECT_SESSIONS,
            params=ProjectsProjectSessionsParams.from_fields(
                project_id=project_id, profile=profile, session_limit=session_limit
            ),
            timeout=timeout,
        )
        return decode_result(ProjectsProjectSessionsResult, rpc_reply)

    async def record_repos(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        repos: builtins.list[RecordRepoItem | str] | None | MISSING = MISSING,
        discovery_policy: RepoDiscoveryPolicyParams | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProjectsRecordReposResult:
        """Persist repo roots found by the client's (desktop-side) scan; return the
        merged list."""
        rpc_reply = await self._executor.execute(
            method=ProjectsCommand.RECORD_REPOS,
            params=ProjectsRecordReposParams.from_fields(
                profile=profile, repos=repos, discovery_policy=discovery_policy
            ),
            timeout=timeout,
        )
        return decode_result(ProjectsRecordReposResult, rpc_reply)

    async def remove_folder(
        self,
        *,
        id: str,
        path: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProjectResult:
        """Detach a folder from a project."""
        rpc_reply = await self._executor.execute(
            method=ProjectsCommand.REMOVE_FOLDER,
            params=ProjectFolderParams.from_fields(id=id, path=path, profile=profile),
            timeout=timeout,
        )
        return decode_result(ProjectResult, rpc_reply)

    async def set_active(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ActiveIdResult:
        """Switch (or clear) the active project for the profile."""
        rpc_reply = await self._executor.execute(
            method=ProjectsCommand.SET_ACTIVE,
            params=ProjectsSetActiveParams.from_fields(profile=profile, id=id),
            timeout=timeout,
        )
        return decode_result(ActiveIdResult, rpc_reply)

    async def set_primary(
        self,
        *,
        id: str,
        path: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProjectResult:
        """Make one attached folder the project's primary path."""
        rpc_reply = await self._executor.execute(
            method=ProjectsCommand.SET_PRIMARY,
            params=ProjectFolderParams.from_fields(id=id, path=path, profile=profile),
            timeout=timeout,
        )
        return decode_result(ProjectResult, rpc_reply)

    async def tree(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        preview_limit: int | None | MISSING = MISSING,
        session_limit: int | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProjectsTreeResult:
        """Project → repo → lane overview with counts and a few preview sessions
        per project."""
        rpc_reply = await self._executor.execute(
            method=ProjectsCommand.TREE,
            params=ProjectsTreeParams.from_fields(
                profile=profile,
                preview_limit=preview_limit,
                session_limit=session_limit,
            ),
            timeout=timeout,
        )
        return decode_result(ProjectsTreeResult, rpc_reply)

    async def update(
        self,
        *,
        id: str,
        profile: str | None | MISSING = MISSING,
        name: str | None | MISSING = MISSING,
        description: str | None | MISSING = MISSING,
        icon: str | None | MISSING = MISSING,
        color: str | None | MISSING = MISSING,
        board_slug: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProjectResult:
        """Patch a project's display fields; answers the refreshed project."""
        rpc_reply = await self._executor.execute(
            method=ProjectsCommand.UPDATE,
            params=ProjectsUpdateParams.from_fields(
                id=id,
                profile=profile,
                name=name,
                description=description,
                icon=icon,
                color=color,
                board_slug=board_slug,
            ),
            timeout=timeout,
        )
        return decode_result(ProjectResult, rpc_reply)
