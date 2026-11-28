# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import Field

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams


class PetCancelParams(RequestParams):
    profile: str | None = None
    token: str | None = None


class PetCancelResult(IncomingModel):
    ok: bool


class PetCellsParams(RequestParams):
    profile: str | None = None
    state: str | None = None
    cols: int | None = None
    graphics: bool = False
    terminal: Literal["kitty", "unicode"] = "unicode"


class PetCellsResult(IncomingModel):
    enabled: bool
    slug: str | None = None
    displayName: str | None = None
    state: str | None = None
    cols: int | None = None
    frameMs: float | None = None
    frames: Annotated[
        list[list[list[list[int]]]] | list[str] | None, Field(title="Frames")
    ] = None
    scale: float | None = None
    graphics: str | None = None
    imageId: int | None = None
    color: str | None = None
    rows: int | None = None
    placeholder: Annotated[list[str] | None, Field(title="Placeholder")] = None


class PetChangedPayload(IncomingModel):
    enabled: bool
    slug: str | None = None
    displayName: str | None = None
    scale: float | None = None
    spritesheetRevision: str | None = None


class PetDraft(IncomingModel):
    index: int
    dataUri: str


class PetExportResult(IncomingModel):
    ok: bool
    filename: str
    zipBase64: str


class PetGalleryEntry(IncomingModel):
    slug: str
    displayName: str
    installed: bool
    spritesheetUrl: str = ""
    curated: bool | None = None
    generated: bool = False


class PetGalleryParams(RequestParams):
    profile: str | None = None
    localOnly: bool = False


class PetGalleryResult(IncomingModel):
    enabled: bool
    active: str = ""
    pets: Annotated[list[PetGalleryEntry] | MISSING, Field(title="Pets")] = MISSING


class PetGenProvider(IncomingModel):
    name: str
    label: str
    default: bool


class PetGenerateParams(RequestParams):
    profile: str | None = None
    prompt: str | None = None
    referenceImage: str | None = None
    count: int | None = None
    style: str | None = None
    provider: str | None = None


class PetGenerateProgressPayload(IncomingModel):
    token: str
    count: int
    index: int | None = None
    dataUri: str | None = None


class PetGenerateResult(IncomingModel):
    ok: bool
    token: str
    drafts: Annotated[list[PetDraft], Field(title="Drafts")]


class PetGenerateStatusResult(IncomingModel):
    available: bool
    providers: Annotated[list[PetGenProvider], Field(title="Providers")]


class PetHatchParams(RequestParams):
    profile: str | None = None
    token: str
    name: str
    cancelToken: str | None = None
    index: int | None = None
    description: str | None = None
    prompt: str | None = None
    style: str | None = None
    provider: str | None = None


class PetHatchProgressPayload(IncomingModel):
    event: str
    detail: str | None = None
    state: str | None = None
    done: str | None = None
    total: str | None = None


class PetInfoMetaResult(IncomingModel):
    enabled: bool
    slug: str | None = None
    displayName: str | None = None
    scale: float | None = None
    spritesheetRevision: str | None = None


class PetInfoParams(RequestParams):
    profile: str | None = None
    knownRevision: str | None = None


class PetInfoResult(IncomingModel):
    enabled: bool
    slug: str | None = None
    displayName: str | None = None
    mime: str | None = None
    spritesheetBase64: str | None = None
    spritesheetRevision: str | None = None
    spritesheetUnchanged: bool | None = None
    frameW: int | None = None
    frameH: int | None = None
    framesPerState: int | None = None
    framesByState: Annotated[dict[str, int] | None, Field(title="Framesbystate")] = None
    framesByRow: Annotated[dict[str, int] | None, Field(title="Framesbyrow")] = None
    loopMs: int | None = None
    scale: float | None = None
    stateRows: Annotated[list[str] | None, Field(title="Staterows")] = None


class PetRenameParams(RequestParams):
    profile: str | None = None
    slug: str
    name: str


class PetScaleParams(RequestParams):
    profile: str | None = None
    scale: Any = None


class PetScaleResult(IncomingModel):
    ok: bool
    scale: float


class PetSlugParams(RequestParams):
    profile: str | None = None
    slug: str


class PetSlugResult(IncomingModel):
    ok: bool
    slug: str
    displayName: str | None = None


class PetSpritePayload(IncomingModel):
    slug: str | None = None
    displayName: str | None = None
    mime: str | None = None
    spritesheetBase64: str | None = None
    spritesheetRevision: str | None = None
    frameW: int | None = None
    frameH: int | None = None
    framesPerState: int | None = None
    framesByState: Annotated[dict[str, int] | None, Field(title="Framesbystate")] = None
    framesByRow: Annotated[dict[str, int] | None, Field(title="Framesbyrow")] = None
    loopMs: int | None = None
    scale: float | None = None
    stateRows: Annotated[list[str] | None, Field(title="Staterows")] = None


class PetThumbParams(RequestParams):
    profile: str | None = None
    slug: str
    url: str | None = None


class PetThumbResult(IncomingModel):
    ok: bool
    slug: str
    dataUri: str | None = None


class PetHatchResult(IncomingModel):
    ok: bool
    slug: str
    displayName: str
    warnings: Annotated[list[Any] | MISSING, Field(title="Warnings")] = MISSING
    pet: PetSpritePayload
