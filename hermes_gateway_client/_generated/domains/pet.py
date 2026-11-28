# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class PetAPI(Namespace):
    async def cancel(
        self, params: models.PetCancelParams, *, timeout: float = 30
    ) -> models.PetCancelResult:
        return cast(
            models.PetCancelResult, await self._invoke("pet.cancel", params, timeout)
        )

    async def cells(
        self, params: models.PetCellsParams, *, timeout: float = 30
    ) -> models.PetCellsResult:
        return cast(
            models.PetCellsResult, await self._invoke("pet.cells", params, timeout)
        )

    async def disable(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.OkResult:
        return cast(models.OkResult, await self._invoke("pet.disable", params, timeout))

    async def export(
        self, params: models.PetSlugParams, *, timeout: float = 30
    ) -> models.PetExportResult:
        return cast(
            models.PetExportResult, await self._invoke("pet.export", params, timeout)
        )

    async def gallery(
        self, params: models.PetGalleryParams, *, timeout: float = 30
    ) -> models.PetGalleryResult:
        return cast(
            models.PetGalleryResult, await self._invoke("pet.gallery", params, timeout)
        )

    async def generate(
        self, params: models.PetGenerateParams, *, timeout: float = 30
    ) -> models.PetGenerateResult:
        return cast(
            models.PetGenerateResult,
            await self._invoke("pet.generate", params, timeout),
        )

    async def generate_status(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.PetGenerateStatusResult:
        return cast(
            models.PetGenerateStatusResult,
            await self._invoke("pet.generate.status", params, timeout),
        )

    async def hatch(
        self, params: models.PetHatchParams, *, timeout: float = 30
    ) -> models.PetHatchResult:
        return cast(
            models.PetHatchResult, await self._invoke("pet.hatch", params, timeout)
        )

    async def info(
        self, params: models.PetInfoParams, *, timeout: float = 30
    ) -> models.PetInfoResult:
        return cast(
            models.PetInfoResult, await self._invoke("pet.info", params, timeout)
        )

    async def info_meta(
        self, params: models.ProfileParams, *, timeout: float = 30
    ) -> models.PetInfoMetaResult:
        return cast(
            models.PetInfoMetaResult,
            await self._invoke("pet.info.meta", params, timeout),
        )

    async def remove(
        self, params: models.PetSlugParams, *, timeout: float = 30
    ) -> models.PetSlugResult:
        return cast(
            models.PetSlugResult, await self._invoke("pet.remove", params, timeout)
        )

    async def rename(
        self, params: models.PetRenameParams, *, timeout: float = 30
    ) -> models.PetSlugResult:
        return cast(
            models.PetSlugResult, await self._invoke("pet.rename", params, timeout)
        )

    async def scale(
        self, params: models.PetScaleParams, *, timeout: float = 30
    ) -> models.PetScaleResult:
        return cast(
            models.PetScaleResult, await self._invoke("pet.scale", params, timeout)
        )

    async def select(
        self, params: models.PetSlugParams, *, timeout: float = 30
    ) -> models.PetSlugResult:
        return cast(
            models.PetSlugResult, await self._invoke("pet.select", params, timeout)
        )

    async def thumb(
        self, params: models.PetThumbParams, *, timeout: float = 30
    ) -> models.PetThumbResult:
        return cast(
            models.PetThumbResult, await self._invoke("pet.thumb", params, timeout)
        )
