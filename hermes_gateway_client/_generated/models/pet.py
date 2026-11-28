# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from ._missing import MISSING


class PetCancelParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    token: Annotated[str | None, Field(title="Token")] = None


class PetCancelResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]


class PetCellsParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    state: Annotated[str | None, Field(title="State")] = None
    cols: Annotated[int | None, Field(title="Cols")] = None
    graphics: Annotated[bool, Field(title="Graphics")] = False
    terminal: Annotated[Literal["kitty", "unicode"], Field(title="Terminal")] = (
        "unicode"
    )


class PetCellsResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    enabled: Annotated[bool, Field(title="Enabled")]
    slug: Annotated[str | None, Field(title="Slug")] = None
    displayName: Annotated[str | None, Field(title="Displayname")] = None
    state: Annotated[str | None, Field(title="State")] = None
    cols: Annotated[int | None, Field(title="Cols")] = None
    frameMs: Annotated[float | None, Field(title="Framems")] = None
    frames: Annotated[
        list[list[list[list[int]]]] | list[str] | None, Field(title="Frames")
    ] = None
    scale: Annotated[float | None, Field(title="Scale")] = None
    graphics: Annotated[str | None, Field(title="Graphics")] = None
    imageId: Annotated[int | None, Field(title="Imageid")] = None
    color: Annotated[str | None, Field(title="Color")] = None
    rows: Annotated[int | None, Field(title="Rows")] = None
    placeholder: Annotated[list[str] | None, Field(title="Placeholder")] = None


class PetChangedPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    enabled: Annotated[bool, Field(title="Enabled")]
    slug: Annotated[str | None, Field(title="Slug")] = None
    displayName: Annotated[str | None, Field(title="Displayname")] = None
    scale: Annotated[float | None, Field(title="Scale")] = None
    spritesheetRevision: Annotated[str | None, Field(title="Spritesheetrevision")] = (
        None
    )


class PetDraft(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    index: Annotated[int, Field(title="Index")]
    dataUri: Annotated[str, Field(title="Datauri")]


class PetExportResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    filename: Annotated[str, Field(title="Filename")]
    zipBase64: Annotated[str, Field(title="Zipbase64")]


class PetGalleryEntry(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    slug: Annotated[str, Field(title="Slug")]
    displayName: Annotated[str, Field(title="Displayname")]
    installed: Annotated[bool, Field(title="Installed")]
    spritesheetUrl: Annotated[str, Field(title="Spritesheeturl")] = ""
    curated: Annotated[bool | None, Field(title="Curated")] = None
    generated: Annotated[bool, Field(title="Generated")] = False


class PetGalleryParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    localOnly: Annotated[bool, Field(title="Localonly")] = False


class PetGalleryResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    enabled: Annotated[bool, Field(title="Enabled")]
    active: Annotated[str, Field(title="Active")] = ""
    pets: Annotated[list[PetGalleryEntry] | MISSING, Field(title="Pets")] = MISSING


class PetGenProvider(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    label: Annotated[str, Field(title="Label")]
    default: Annotated[bool, Field(title="Default")]


class PetGenerateParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    prompt: Annotated[str | None, Field(title="Prompt")] = None
    referenceImage: Annotated[str | None, Field(title="Referenceimage")] = None
    count: Annotated[int | None, Field(title="Count")] = None
    style: Annotated[str | None, Field(title="Style")] = None
    provider: Annotated[str | None, Field(title="Provider")] = None


class PetGenerateProgressPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    token: Annotated[str, Field(title="Token")]
    count: Annotated[int, Field(title="Count")]
    index: Annotated[int | None, Field(title="Index")] = None
    dataUri: Annotated[str | None, Field(title="Datauri")] = None


class PetGenerateResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    token: Annotated[str, Field(title="Token")]
    drafts: Annotated[list[PetDraft], Field(title="Drafts")]


class PetGenerateStatusResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    available: Annotated[bool, Field(title="Available")]
    providers: Annotated[list[PetGenProvider], Field(title="Providers")]


class PetHatchParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    token: Annotated[str, Field(title="Token")]
    name: Annotated[str, Field(title="Name")]
    cancelToken: Annotated[str | None, Field(title="Canceltoken")] = None
    index: Annotated[int | None, Field(title="Index")] = None
    description: Annotated[str | None, Field(title="Description")] = None
    prompt: Annotated[str | None, Field(title="Prompt")] = None
    style: Annotated[str | None, Field(title="Style")] = None
    provider: Annotated[str | None, Field(title="Provider")] = None


class PetHatchProgressPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    event: Annotated[str, Field(title="Event")]
    detail: Annotated[str | None, Field(title="Detail")] = None
    state: Annotated[str | None, Field(title="State")] = None
    done: Annotated[str | None, Field(title="Done")] = None
    total: Annotated[str | None, Field(title="Total")] = None


class PetInfoMetaResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    enabled: Annotated[bool, Field(title="Enabled")]
    slug: Annotated[str | None, Field(title="Slug")] = None
    displayName: Annotated[str | None, Field(title="Displayname")] = None
    scale: Annotated[float | None, Field(title="Scale")] = None
    spritesheetRevision: Annotated[str | None, Field(title="Spritesheetrevision")] = (
        None
    )


class PetInfoParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    knownRevision: Annotated[str | None, Field(title="Knownrevision")] = None


class PetInfoResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    enabled: Annotated[bool, Field(title="Enabled")]
    slug: Annotated[str | None, Field(title="Slug")] = None
    displayName: Annotated[str | None, Field(title="Displayname")] = None
    mime: Annotated[str | None, Field(title="Mime")] = None
    spritesheetBase64: Annotated[str | None, Field(title="Spritesheetbase64")] = None
    spritesheetRevision: Annotated[str | None, Field(title="Spritesheetrevision")] = (
        None
    )
    spritesheetUnchanged: Annotated[
        bool | None, Field(title="Spritesheetunchanged")
    ] = None
    frameW: Annotated[int | None, Field(title="Framew")] = None
    frameH: Annotated[int | None, Field(title="Frameh")] = None
    framesPerState: Annotated[int | None, Field(title="Framesperstate")] = None
    framesByState: Annotated[dict[str, int] | None, Field(title="Framesbystate")] = None
    framesByRow: Annotated[dict[str, int] | None, Field(title="Framesbyrow")] = None
    loopMs: Annotated[int | None, Field(title="Loopms")] = None
    scale: Annotated[float | None, Field(title="Scale")] = None
    stateRows: Annotated[list[str] | None, Field(title="Staterows")] = None


class PetRenameParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    slug: Annotated[str, Field(title="Slug")]
    name: Annotated[str, Field(title="Name")]


class PetScaleParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    scale: Annotated[Any, Field(title="Scale")] = None


class PetScaleResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    scale: Annotated[float, Field(title="Scale")]


class PetSlugParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    slug: Annotated[str, Field(title="Slug")]


class PetSlugResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    slug: Annotated[str, Field(title="Slug")]
    displayName: Annotated[str | None, Field(title="Displayname")] = None


class PetSpritePayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    slug: Annotated[str | None, Field(title="Slug")] = None
    displayName: Annotated[str | None, Field(title="Displayname")] = None
    mime: Annotated[str | None, Field(title="Mime")] = None
    spritesheetBase64: Annotated[str | None, Field(title="Spritesheetbase64")] = None
    spritesheetRevision: Annotated[str | None, Field(title="Spritesheetrevision")] = (
        None
    )
    frameW: Annotated[int | None, Field(title="Framew")] = None
    frameH: Annotated[int | None, Field(title="Frameh")] = None
    framesPerState: Annotated[int | None, Field(title="Framesperstate")] = None
    framesByState: Annotated[dict[str, int] | None, Field(title="Framesbystate")] = None
    framesByRow: Annotated[dict[str, int] | None, Field(title="Framesbyrow")] = None
    loopMs: Annotated[int | None, Field(title="Loopms")] = None
    scale: Annotated[float | None, Field(title="Scale")] = None
    stateRows: Annotated[list[str] | None, Field(title="Staterows")] = None


class PetThumbParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    slug: Annotated[str, Field(title="Slug")]
    url: Annotated[str | None, Field(title="Url")] = None


class PetThumbResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    slug: Annotated[str, Field(title="Slug")]
    dataUri: Annotated[str | None, Field(title="Datauri")] = None


class PetHatchResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    slug: Annotated[str, Field(title="Slug")]
    displayName: Annotated[str, Field(title="Displayname")]
    warnings: Annotated[list[Any] | MISSING, Field(title="Warnings")] = MISSING
    pet: PetSpritePayload
