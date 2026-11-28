# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class SetupAPI(Namespace):
    async def runtime_check(
        self, params: models.SetupRuntimeCheckParams, *, timeout: float = 30
    ) -> models.SetupRuntimeCheckResult:
        return cast(
            models.SetupRuntimeCheckResult,
            await self._invoke("setup.runtime_check", params, timeout),
        )

    async def status(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.SetupStatusResult:
        return cast(
            models.SetupStatusResult,
            await self._invoke("setup.status", params, timeout),
        )
