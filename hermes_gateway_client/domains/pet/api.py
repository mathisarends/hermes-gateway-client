# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import OkResult, ProfileParams
from hermes_gateway_client.rpc import RpcNamespace

from .models import (
    PetCancelParams,
    PetCancelResult,
    PetCellsParams,
    PetCellsResult,
    PetExportResult,
    PetGalleryParams,
    PetGalleryResult,
    PetGenerateParams,
    PetGenerateResult,
    PetGenerateStatusResult,
    PetHatchParams,
    PetHatchResult,
    PetInfoMetaResult,
    PetInfoParams,
    PetInfoResult,
    PetRenameParams,
    PetScaleParams,
    PetScaleResult,
    PetSlugParams,
    PetSlugResult,
    PetThumbParams,
    PetThumbResult,
)


class PetApi(RpcNamespace):
    async def cancel(
        self, params: PetCancelParams | None = None, *, timeout: float = 30
    ) -> PetCancelResult:
        """Stop an in-flight pet generate/hatch by token (idempotent)."""
        return await self._call("pet.cancel", params, PetCancelResult, timeout=timeout)

    async def cells(
        self, params: PetCellsParams | None = None, *, timeout: float = 30
    ) -> PetCellsResult:
        """Half-block cell frames (or a kitty placement) for one pet state."""
        return await self._call("pet.cells", params, PetCellsResult, timeout=timeout)

    async def disable(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> OkResult:
        """Turn the pet display off from the desktop picker."""
        return await self._call("pet.disable", params, OkResult, timeout=timeout)

    async def export(
        self, params: PetSlugParams, *, timeout: float = 30
    ) -> PetExportResult:
        """Export an installed pet as a re-importable .zip."""
        return await self._call("pet.export", params, PetExportResult, timeout=timeout)

    async def gallery(
        self, params: PetGalleryParams | None = None, *, timeout: float = 30
    ) -> PetGalleryResult:
        """Petdex gallery + local install state (installed-only offline); localOnly
        skips the remote manifest."""
        return await self._call(
            "pet.gallery", params, PetGalleryResult, timeout=timeout
        )

    async def generate(
        self, params: PetGenerateParams | None = None, *, timeout: float = 30
    ) -> PetGenerateResult:
        """Candidate base looks for a new pet (draft step); drafts also stream via
        pet.generate.progress."""
        return await self._call(
            "pet.generate", params, PetGenerateResult, timeout=timeout
        )

    async def generate_status(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> PetGenerateStatusResult:
        """Whether pet generation is possible (a reference-capable image backend)
        and which providers."""
        return await self._call(
            "pet.generate.status", params, PetGenerateStatusResult, timeout=timeout
        )

    async def hatch(
        self, params: PetHatchParams, *, timeout: float = 30
    ) -> PetHatchResult:
        """Turn a base draft into a full spritesheet pet; progress streams via
        pet.hatch.progress."""
        return await self._call("pet.hatch", params, PetHatchResult, timeout=timeout)

    async def info(
        self, params: PetInfoParams | None = None, *, timeout: float = 30
    ) -> PetInfoResult:
        """Active pet for sprite renderers: spritesheet (base64) + frame geometry +
        state-row taxonomy."""
        return await self._call("pet.info", params, PetInfoResult, timeout=timeout)

    async def info_meta(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> PetInfoMetaResult:
        """Cheap active-pet metadata used to avoid full payload refreshes."""
        return await self._call(
            "pet.info.meta", params, PetInfoMetaResult, timeout=timeout
        )

    async def remove(
        self, params: PetSlugParams, *, timeout: float = 30
    ) -> PetSlugResult:
        """Uninstall a pet (delete its directory); if it was active, turn the
        display off."""
        return await self._call("pet.remove", params, PetSlugResult, timeout=timeout)

    async def rename(
        self, params: PetRenameParams, *, timeout: float = 30
    ) -> PetSlugResult:
        """Rename a pet's display name + realign its slug/dir; follows the active
        slug in config."""
        return await self._call("pet.rename", params, PetSlugResult, timeout=timeout)

    async def scale(
        self, params: PetScaleParams | None = None, *, timeout: float = 30
    ) -> PetScaleResult:
        """Persist display.pet.scale (clamped to engine bounds) from the desktop
        slider."""
        return await self._call("pet.scale", params, PetScaleResult, timeout=timeout)

    async def select(
        self, params: PetSlugParams, *, timeout: float = 30
    ) -> PetSlugResult:
        """Adopt a pet: install (if needed) + activate; writes display.pet.* to
        config."""
        return await self._call("pet.select", params, PetSlugResult, timeout=timeout)

    async def thumb(
        self, params: PetThumbParams, *, timeout: float = 30
    ) -> PetThumbResult:
        """Idle-frame PNG data URI for the picker (desktop CSP breaks CDN <img>)."""
        return await self._call("pet.thumb", params, PetThumbResult, timeout=timeout)
