# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class ConfigAPI(Namespace):
    async def get(
        self, params: models.ConfigGetParams, *, timeout: float = 30
    ) -> models.ConfigGetResult | models.CanonicalConfigGetResult:
        return cast(
            models.ConfigGetResult | models.CanonicalConfigGetResult,
            await self._invoke("config.get", params, timeout),
        )

    async def set(
        self,
        params: models.ConfigSetParams | models.CanonicalConfigSetParams,
        *,
        timeout: float = 30,
    ) -> models.ConfigSetResult:
        return cast(
            models.ConfigSetResult, await self._invoke("config.set", params, timeout)
        )

    async def show(
        self, params: models.ConfigShowParams, *, timeout: float = 30
    ) -> models.ConfigShowResult:
        return cast(
            models.ConfigShowResult, await self._invoke("config.show", params, timeout)
        )
