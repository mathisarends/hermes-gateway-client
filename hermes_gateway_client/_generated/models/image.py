# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class CanonicalAttachedImageResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str | None, Field(title="Name")] = None
    width: Annotated[int | None, Field(title="Width")] = None
    height: Annotated[int | None, Field(title="Height")] = None
    token_estimate: Annotated[int | None, Field(title="Token Estimate")] = None
    attached: Annotated[bool, Field(title="Attached")]
    path: Annotated[str | None, Field(title="Path")] = None
    count: Annotated[int | None, Field(title="Count")] = None
    remainder: Annotated[str | None, Field(title="Remainder")] = None
    text: Annotated[str | None, Field(title="Text")] = None
    bytes: Annotated[int | None, Field(title="Bytes")] = None
    message: Annotated[str | None, Field(title="Message")] = None
    mime: Annotated[str, Field(title="Mime")]


class ImageAttachBytesParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    content_base64: Annotated[str | None, Field(title="Content Base64")] = None
    data: Annotated[str | None, Field(title="Data")] = None
    filename: Annotated[str | None, Field(title="Filename")] = None
    ext: Annotated[str | None, Field(title="Ext")] = None


class ImageAttachParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    path: Annotated[str, Field(title="Path")]


class ImageDetachParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    path: Annotated[str, Field(title="Path")]


class ImageDetachResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    detached: Annotated[bool, Field(title="Detached")]
    count: Annotated[int, Field(title="Count")]


class ImageGenerateParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    prompt: Annotated[str | None, Field(title="Prompt")] = None
    aspect_ratio: Annotated[str | None, Field(title="Aspect Ratio")] = None
    probe: Annotated[Any, Field(title="Probe")] = None
    max_bytes: Annotated[int | None, Field(title="Max Bytes")] = None


class ImageGenerateResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    available: Annotated[bool, Field(title="Available")]
    success: Annotated[bool | None, Field(title="Success")] = None
    image: Annotated[str | None, Field(title="Image")] = None
    image_data: Annotated[str | None, Field(title="Image Data")] = None
    error: Annotated[str | None, Field(title="Error")] = None


class ImageRenderParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    path: Annotated[str, Field(title="Path")]
    cols: Annotated[int, Field(title="Cols")]
    rows: Annotated[int, Field(title="Rows")]
    graphics: Annotated[bool, Field(title="Graphics")] = False
    terminal: Annotated[Literal["kitty", "unicode"], Field(title="Terminal")] = (
        "unicode"
    )


class ImageRenderResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    mode: Annotated[Literal["kitty", "unicode", "off"], Field(title="Mode")]
    cols: Annotated[int | None, Field(title="Cols")] = None
    rows: Annotated[int | None, Field(title="Rows")] = None
    color: Annotated[str | None, Field(title="Color")] = None
    transmit: Annotated[str | None, Field(title="Transmit")] = None
    placeholder: Annotated[list[str] | None, Field(title="Placeholder")] = None
    cells: Annotated[list[list[list[int]]] | None, Field(title="Cells")] = None
