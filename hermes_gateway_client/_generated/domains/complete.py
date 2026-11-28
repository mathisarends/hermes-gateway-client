# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class CompleteAPI(Namespace):
    async def path(
        self, params: models.CompletePathParams, *, timeout: float = 30
    ) -> models.CompletionItemsResult:
        return cast(
            models.CompletionItemsResult,
            await self._invoke("complete.path", params, timeout),
        )

    async def slash(
        self, params: models.CompleteSlashParams, *, timeout: float = 30
    ) -> models.CompleteSlashResult:
        return cast(
            models.CompleteSlashResult,
            await self._invoke("complete.slash", params, timeout),
        )
