# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class RollbackAPI(Namespace):
    async def diff(
        self, params: models.RollbackDiffParams, *, timeout: float = 30
    ) -> models.RollbackDiffResult:
        return cast(
            models.RollbackDiffResult,
            await self._invoke("rollback.diff", params, timeout),
        )

    async def list(
        self, params: models.RollbackListParams, *, timeout: float = 30
    ) -> models.RollbackListResult:
        return cast(
            models.RollbackListResult,
            await self._invoke("rollback.list", params, timeout),
        )

    async def restore(
        self, params: models.RollbackRestoreParams, *, timeout: float = 30
    ) -> models.RollbackRestoreResult:
        return cast(
            models.RollbackRestoreResult,
            await self._invoke("rollback.restore", params, timeout),
        )

    async def session_diff(
        self, params: models.RollbackSessionDiffParams, *, timeout: float = 30
    ) -> models.RollbackSessionDiffResult:
        return cast(
            models.RollbackSessionDiffResult,
            await self._invoke("rollback.session_diff", params, timeout),
        )
