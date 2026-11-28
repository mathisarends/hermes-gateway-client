# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Any, Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import OkResult, ProfileParams
from hermes_gateway_client.rpc import RpcExecutor, decode_result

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


class PetCommand(StrEnum):
    CANCEL = "pet.cancel"
    CELLS = "pet.cells"
    DISABLE = "pet.disable"
    EXPORT = "pet.export"
    GALLERY = "pet.gallery"
    GENERATE = "pet.generate"
    GENERATE_STATUS = "pet.generate.status"
    HATCH = "pet.hatch"
    INFO = "pet.info"
    INFO_META = "pet.info.meta"
    REMOVE = "pet.remove"
    RENAME = "pet.rename"
    SCALE = "pet.scale"
    SELECT = "pet.select"
    THUMB = "pet.thumb"


class PetApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def cancel(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        token: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> PetCancelResult:
        """Stop an in-flight pet generate/hatch by token (idempotent)."""
        rpc_reply = await self._executor.execute(
            method=PetCommand.CANCEL,
            params=PetCancelParams.from_fields(profile=profile, token=token),
            timeout=timeout,
        )
        return decode_result(PetCancelResult, rpc_reply)

    async def cells(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        state: str | None | MISSING = MISSING,
        cols: int | None | MISSING = MISSING,
        graphics: bool | MISSING = MISSING,
        terminal: Literal["kitty", "unicode"] | MISSING = MISSING,
        timeout: float = 30,
    ) -> PetCellsResult:
        """Half-block cell frames (or a kitty placement) for one pet state."""
        rpc_reply = await self._executor.execute(
            method=PetCommand.CELLS,
            params=PetCellsParams.from_fields(
                profile=profile,
                state=state,
                cols=cols,
                graphics=graphics,
                terminal=terminal,
            ),
            timeout=timeout,
        )
        return decode_result(PetCellsResult, rpc_reply)

    async def disable(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> OkResult:
        """Turn the pet display off from the desktop picker."""
        rpc_reply = await self._executor.execute(
            method=PetCommand.DISABLE,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(OkResult, rpc_reply)

    async def export(
        self, *, slug: str, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> PetExportResult:
        """Export an installed pet as a re-importable .zip."""
        rpc_reply = await self._executor.execute(
            method=PetCommand.EXPORT,
            params=PetSlugParams.from_fields(slug=slug, profile=profile),
            timeout=timeout,
        )
        return decode_result(PetExportResult, rpc_reply)

    async def gallery(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        localOnly: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> PetGalleryResult:
        """Petdex gallery + local install state (installed-only offline); localOnly
        skips the remote manifest."""
        rpc_reply = await self._executor.execute(
            method=PetCommand.GALLERY,
            params=PetGalleryParams.from_fields(profile=profile, localOnly=localOnly),
            timeout=timeout,
        )
        return decode_result(PetGalleryResult, rpc_reply)

    async def generate(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        prompt: str | None | MISSING = MISSING,
        referenceImage: str | None | MISSING = MISSING,
        count: int | None | MISSING = MISSING,
        style: str | None | MISSING = MISSING,
        provider: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> PetGenerateResult:
        """Candidate base looks for a new pet (draft step); drafts also stream via
        pet.generate.progress."""
        rpc_reply = await self._executor.execute(
            method=PetCommand.GENERATE,
            params=PetGenerateParams.from_fields(
                profile=profile,
                prompt=prompt,
                referenceImage=referenceImage,
                count=count,
                style=style,
                provider=provider,
            ),
            timeout=timeout,
        )
        return decode_result(PetGenerateResult, rpc_reply)

    async def generate_status(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> PetGenerateStatusResult:
        """Whether pet generation is possible (a reference-capable image backend)
        and which providers."""
        rpc_reply = await self._executor.execute(
            method=PetCommand.GENERATE_STATUS,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(PetGenerateStatusResult, rpc_reply)

    async def hatch(
        self,
        *,
        token: str,
        name: str,
        profile: str | None | MISSING = MISSING,
        cancelToken: str | None | MISSING = MISSING,
        index: int | None | MISSING = MISSING,
        description: str | None | MISSING = MISSING,
        prompt: str | None | MISSING = MISSING,
        style: str | None | MISSING = MISSING,
        provider: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> PetHatchResult:
        """Turn a base draft into a full spritesheet pet; progress streams via
        pet.hatch.progress."""
        rpc_reply = await self._executor.execute(
            method=PetCommand.HATCH,
            params=PetHatchParams.from_fields(
                token=token,
                name=name,
                profile=profile,
                cancelToken=cancelToken,
                index=index,
                description=description,
                prompt=prompt,
                style=style,
                provider=provider,
            ),
            timeout=timeout,
        )
        return decode_result(PetHatchResult, rpc_reply)

    async def info(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        knownRevision: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> PetInfoResult:
        """Active pet for sprite renderers: spritesheet (base64) + frame geometry +
        state-row taxonomy."""
        rpc_reply = await self._executor.execute(
            method=PetCommand.INFO,
            params=PetInfoParams.from_fields(
                profile=profile, knownRevision=knownRevision
            ),
            timeout=timeout,
        )
        return decode_result(PetInfoResult, rpc_reply)

    async def info_meta(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> PetInfoMetaResult:
        """Cheap active-pet metadata used to avoid full payload refreshes."""
        rpc_reply = await self._executor.execute(
            method=PetCommand.INFO_META,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(PetInfoMetaResult, rpc_reply)

    async def remove(
        self, *, slug: str, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> PetSlugResult:
        """Uninstall a pet (delete its directory); if it was active, turn the
        display off."""
        rpc_reply = await self._executor.execute(
            method=PetCommand.REMOVE,
            params=PetSlugParams.from_fields(slug=slug, profile=profile),
            timeout=timeout,
        )
        return decode_result(PetSlugResult, rpc_reply)

    async def rename(
        self,
        *,
        slug: str,
        name: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> PetSlugResult:
        """Rename a pet's display name + realign its slug/dir; follows the active
        slug in config."""
        rpc_reply = await self._executor.execute(
            method=PetCommand.RENAME,
            params=PetRenameParams.from_fields(slug=slug, name=name, profile=profile),
            timeout=timeout,
        )
        return decode_result(PetSlugResult, rpc_reply)

    async def scale(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        scale: Any = MISSING,
        timeout: float = 30,
    ) -> PetScaleResult:
        """Persist display.pet.scale (clamped to engine bounds) from the desktop
        slider."""
        rpc_reply = await self._executor.execute(
            method=PetCommand.SCALE,
            params=PetScaleParams.from_fields(profile=profile, scale=scale),
            timeout=timeout,
        )
        return decode_result(PetScaleResult, rpc_reply)

    async def select(
        self, *, slug: str, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> PetSlugResult:
        """Adopt a pet: install (if needed) + activate; writes display.pet.* to
        config."""
        rpc_reply = await self._executor.execute(
            method=PetCommand.SELECT,
            params=PetSlugParams.from_fields(slug=slug, profile=profile),
            timeout=timeout,
        )
        return decode_result(PetSlugResult, rpc_reply)

    async def thumb(
        self,
        *,
        slug: str,
        profile: str | None | MISSING = MISSING,
        url: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> PetThumbResult:
        """Idle-frame PNG data URI for the picker (desktop CSP breaks CDN <img>)."""
        rpc_reply = await self._executor.execute(
            method=PetCommand.THUMB,
            params=PetThumbParams.from_fields(slug=slug, profile=profile, url=url),
            timeout=timeout,
        )
        return decode_result(PetThumbResult, rpc_reply)
