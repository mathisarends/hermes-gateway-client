# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class ImageAPI(Namespace):
    async def attach(
        self, params: models.ImageAttachParams, *, timeout: float = 30
    ) -> models.AttachedImageResult:
        return cast(
            models.AttachedImageResult,
            await self._invoke("image.attach", params, timeout),
        )

    async def attach_bytes(
        self, params: models.ImageAttachBytesParams, *, timeout: float = 30
    ) -> models.AttachedImageResult | models.CanonicalAttachedImageResult:
        return cast(
            models.AttachedImageResult | models.CanonicalAttachedImageResult,
            await self._invoke("image.attach_bytes", params, timeout),
        )

    async def detach(
        self, params: models.ImageDetachParams, *, timeout: float = 30
    ) -> models.ImageDetachResult:
        return cast(
            models.ImageDetachResult,
            await self._invoke("image.detach", params, timeout),
        )

    async def generate(
        self, params: models.ImageGenerateParams, *, timeout: float = 30
    ) -> models.ImageGenerateResult:
        return cast(
            models.ImageGenerateResult,
            await self._invoke("image.generate", params, timeout),
        )

    async def render(
        self, params: models.ImageRenderParams, *, timeout: float = 30
    ) -> models.ImageRenderResult:
        return cast(
            models.ImageRenderResult,
            await self._invoke("image.render", params, timeout),
        )
