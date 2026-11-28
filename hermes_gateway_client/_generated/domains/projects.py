# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class ProjectsAPI(Namespace):
    async def add_folder(
        self, params: models.ProjectsAddFolderParams, *, timeout: float = 30
    ) -> models.ProjectResult:
        return cast(
            models.ProjectResult,
            await self._invoke("projects.add_folder", params, timeout),
        )

    async def archive(
        self, params: models.ProjectsArchiveParams, *, timeout: float = 30
    ) -> models.ProjectsPayload:
        return cast(
            models.ProjectsPayload,
            await self._invoke("projects.archive", params, timeout),
        )

    async def create(
        self, params: models.ProjectsCreateParams, *, timeout: float = 30
    ) -> models.OptionalProjectResult:
        return cast(
            models.OptionalProjectResult,
            await self._invoke("projects.create", params, timeout),
        )

    async def delete(
        self, params: models.ProjectIdParams, *, timeout: float = 30
    ) -> models.ProjectsPayload:
        return cast(
            models.ProjectsPayload,
            await self._invoke("projects.delete", params, timeout),
        )

    async def discover_repos(
        self, params: models.ProjectsDiscoverReposParams, *, timeout: float = 30
    ) -> models.ProjectsDiscoverReposResult:
        return cast(
            models.ProjectsDiscoverReposResult,
            await self._invoke("projects.discover_repos", params, timeout),
        )

    async def for_cwd(
        self, params: models.ProjectsForCwdParams, *, timeout: float = 30
    ) -> models.ProjectsForCwdResult:
        return cast(
            models.ProjectsForCwdResult,
            await self._invoke("projects.for_cwd", params, timeout),
        )

    async def get(
        self, params: models.ProjectIdParams, *, timeout: float = 30
    ) -> models.ProjectResult:
        return cast(
            models.ProjectResult, await self._invoke("projects.get", params, timeout)
        )

    async def list(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.ProjectsPayload:
        return cast(
            models.ProjectsPayload, await self._invoke("projects.list", params, timeout)
        )

    async def project_sessions(
        self, params: models.ProjectsProjectSessionsParams, *, timeout: float = 30
    ) -> models.ProjectsProjectSessionsResult:
        return cast(
            models.ProjectsProjectSessionsResult,
            await self._invoke("projects.project_sessions", params, timeout),
        )

    async def record_repos(
        self, params: models.ProjectsRecordReposParams, *, timeout: float = 30
    ) -> models.ProjectsRecordReposResult:
        return cast(
            models.ProjectsRecordReposResult,
            await self._invoke("projects.record_repos", params, timeout),
        )

    async def remove_folder(
        self, params: models.ProjectFolderParams, *, timeout: float = 30
    ) -> models.ProjectResult:
        return cast(
            models.ProjectResult,
            await self._invoke("projects.remove_folder", params, timeout),
        )

    async def set_active(
        self, params: models.ProjectsSetActiveParams, *, timeout: float = 30
    ) -> models.ActiveIdResult:
        return cast(
            models.ActiveIdResult,
            await self._invoke("projects.set_active", params, timeout),
        )

    async def set_primary(
        self, params: models.ProjectFolderParams, *, timeout: float = 30
    ) -> models.ProjectResult:
        return cast(
            models.ProjectResult,
            await self._invoke("projects.set_primary", params, timeout),
        )

    async def tree(
        self, params: models.ProjectsTreeParams, *, timeout: float = 30
    ) -> models.ProjectsTreeResult:
        return cast(
            models.ProjectsTreeResult,
            await self._invoke("projects.tree", params, timeout),
        )

    async def update(
        self, params: models.ProjectsUpdateParams, *, timeout: float = 30
    ) -> models.ProjectResult:
        return cast(
            models.ProjectResult, await self._invoke("projects.update", params, timeout)
        )
