# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class WorkerAPI(Namespace):
    async def adopt(
        self, params: models.WorkerScopeParams, *, timeout: float = 30
    ) -> models.WorkerExecution:
        return cast(
            models.WorkerExecution, await self._invoke("worker.adopt", params, timeout)
        )

    async def persist(
        self, params: models.WorkerPersistParams, *, timeout: float = 30
    ) -> models.WorkerPersistResult:
        return cast(
            models.WorkerPersistResult,
            await self._invoke("worker.persist", params, timeout),
        )

    async def register(
        self, params: models.WorkerRegisterParams, *, timeout: float = 30
    ) -> models.WorkerExecution:
        return cast(
            models.WorkerExecution,
            await self._invoke("worker.register", params, timeout),
        )
