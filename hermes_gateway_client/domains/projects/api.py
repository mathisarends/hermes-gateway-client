# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcNamespace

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
)


class ProjectsApi(RpcNamespace):
    async def add_folder(
        self, params: ProjectsAddFolderParams, *, timeout: float = 30
    ) -> ProjectResult:
        """Attach a folder to a project (optionally as its primary path)."""
        return await self._call(
            "projects.add_folder", params, ProjectResult, timeout=timeout
        )

    async def archive(
        self, params: ProjectsArchiveParams, *, timeout: float = 30
    ) -> ProjectsPayload:
        """Archive (or with ``restore`` un-archive) a project; answers the full
        listing."""
        return await self._call(
            "projects.archive", params, ProjectsPayload, timeout=timeout
        )

    async def create(
        self, params: ProjectsCreateParams, *, timeout: float = 30
    ) -> OptionalProjectResult:
        """Create a project from a name + folders; duplicate primary paths are
        refused (5063)."""
        return await self._call(
            "projects.create", params, OptionalProjectResult, timeout=timeout
        )

    async def delete(
        self, params: ProjectIdParams, *, timeout: float = 30
    ) -> ProjectsPayload:
        """Delete a project and its folders; answers the full listing."""
        return await self._call(
            "projects.delete", params, ProjectsPayload, timeout=timeout
        )

    async def discover_repos(
        self, params: ProjectsDiscoverReposParams | None = None, *, timeout: float = 30
    ) -> ProjectsDiscoverReposResult:
        """Repos for the desktop overview: scanned-from-disk (cached) ∪ session-
        derived."""
        return await self._call(
            "projects.discover_repos",
            params,
            ProjectsDiscoverReposResult,
            timeout=timeout,
        )

    async def for_cwd(
        self, params: ProjectsForCwdParams | None = None, *, timeout: float = 30
    ) -> ProjectsForCwdResult:
        """Which project (if any) owns a directory, plus the resolved cwd and its
        git branch."""
        return await self._call(
            "projects.for_cwd", params, ProjectsForCwdResult, timeout=timeout
        )

    async def get(
        self, params: ProjectIdParams, *, timeout: float = 30
    ) -> ProjectResult:
        """One stored project with its folders."""
        return await self._call("projects.get", params, ProjectResult, timeout=timeout)

    async def list(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> ProjectsPayload:
        """Every project of the profile (archived included) plus which one is
        active."""
        return await self._call(
            "projects.list", params, ProjectsPayload, timeout=timeout
        )

    async def project_sessions(
        self, params: ProjectsProjectSessionsParams, *, timeout: float = 30
    ) -> ProjectsProjectSessionsResult:
        """Fully hydrated lanes for one project, from the same grouping as
        projects.tree."""
        return await self._call(
            "projects.project_sessions",
            params,
            ProjectsProjectSessionsResult,
            timeout=timeout,
        )

    async def record_repos(
        self, params: ProjectsRecordReposParams | None = None, *, timeout: float = 30
    ) -> ProjectsRecordReposResult:
        """Persist repo roots found by the client's (desktop-side) scan; return the
        merged list."""
        return await self._call(
            "projects.record_repos", params, ProjectsRecordReposResult, timeout=timeout
        )

    async def remove_folder(
        self, params: ProjectFolderParams, *, timeout: float = 30
    ) -> ProjectResult:
        """Detach a folder from a project."""
        return await self._call(
            "projects.remove_folder", params, ProjectResult, timeout=timeout
        )

    async def set_active(
        self, params: ProjectsSetActiveParams | None = None, *, timeout: float = 30
    ) -> ActiveIdResult:
        """Switch (or clear) the active project for the profile."""
        return await self._call(
            "projects.set_active", params, ActiveIdResult, timeout=timeout
        )

    async def set_primary(
        self, params: ProjectFolderParams, *, timeout: float = 30
    ) -> ProjectResult:
        """Make one attached folder the project's primary path."""
        return await self._call(
            "projects.set_primary", params, ProjectResult, timeout=timeout
        )

    async def tree(
        self, params: ProjectsTreeParams | None = None, *, timeout: float = 30
    ) -> ProjectsTreeResult:
        """Project → repo → lane overview with counts and a few preview sessions
        per project."""
        return await self._call(
            "projects.tree", params, ProjectsTreeResult, timeout=timeout
        )

    async def update(
        self, params: ProjectsUpdateParams, *, timeout: float = 30
    ) -> ProjectResult:
        """Patch a project's display fields; answers the refreshed project."""
        return await self._call(
            "projects.update", params, ProjectResult, timeout=timeout
        )
