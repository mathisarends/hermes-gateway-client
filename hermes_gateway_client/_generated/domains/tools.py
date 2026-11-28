# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class ToolsAPI(Namespace):
    async def configure(
        self, params: models.ToolsConfigureParams, *, timeout: float = 30
    ) -> models.ToolsConfigureResult:
        return cast(
            models.ToolsConfigureResult,
            await self._invoke("tools.configure", params, timeout),
        )

    async def list(
        self, params: models.FieldSessionScoped, *, timeout: float = 30
    ) -> models.ToolsetsListResult:
        return cast(
            models.ToolsetsListResult, await self._invoke("tools.list", params, timeout)
        )

    async def show(
        self, params: models.FieldSessionScoped, *, timeout: float = 30
    ) -> models.ToolsShowResult:
        return cast(
            models.ToolsShowResult, await self._invoke("tools.show", params, timeout)
        )
