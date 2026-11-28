# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class LearningAPI(Namespace):
    async def delete(
        self, params: models.LearningNodeParams, *, timeout: float = 30
    ) -> models.LearningMutationResult:
        return cast(
            models.LearningMutationResult,
            await self._invoke("learning.delete", params, timeout),
        )

    async def detail(
        self, params: models.LearningNodeParams, *, timeout: float = 30
    ) -> models.LearningDetailResult:
        return cast(
            models.LearningDetailResult,
            await self._invoke("learning.detail", params, timeout),
        )

    async def edit(
        self, params: models.LearningEditParams, *, timeout: float = 30
    ) -> models.LearningMutationResult:
        return cast(
            models.LearningMutationResult,
            await self._invoke("learning.edit", params, timeout),
        )

    async def frames(
        self, params: models.LearningFramesParams, *, timeout: float = 30
    ) -> models.LearningFramesResult:
        return cast(
            models.LearningFramesResult,
            await self._invoke("learning.frames", params, timeout),
        )
