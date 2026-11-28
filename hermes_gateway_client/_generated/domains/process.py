# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class ProcessAPI(Namespace):
    async def kill(
        self, params: models.ProcessKillParams, *, timeout: float = 30
    ) -> models.ProcessKillResult:
        return cast(
            models.ProcessKillResult,
            await self._invoke("process.kill", params, timeout),
        )

    async def list(
        self, params: models.ProcessListParams, *, timeout: float = 30
    ) -> models.ProcessListResult:
        return cast(
            models.ProcessListResult,
            await self._invoke("process.list", params, timeout),
        )

    async def stop(
        self, params: models.ProcessStopParams, *, timeout: float = 30
    ) -> models.ProcessStopResult:
        return cast(
            models.ProcessStopResult,
            await self._invoke("process.stop", params, timeout),
        )
