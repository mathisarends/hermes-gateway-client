# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class ModelAPI(Namespace):
    async def disconnect(
        self, params: models.ModelDisconnectParams, *, timeout: float = 30
    ) -> models.ModelDisconnectResult:
        return cast(
            models.ModelDisconnectResult,
            await self._invoke("model.disconnect", params, timeout),
        )

    async def options(
        self, params: models.ModelOptionsParams, *, timeout: float = 30
    ) -> models.ModelOptionsResult:
        return cast(
            models.ModelOptionsResult,
            await self._invoke("model.options", params, timeout),
        )

    async def save_key(
        self, params: models.ModelSaveKeyParams, *, timeout: float = 30
    ) -> models.ModelSaveKeyResult:
        return cast(
            models.ModelSaveKeyResult,
            await self._invoke("model.save_key", params, timeout),
        )
