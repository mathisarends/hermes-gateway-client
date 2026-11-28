# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import Field

from hermes_gateway_client._model import IncomingModel, RequestParams


class CanonicalAttachedImageResult(IncomingModel):
    name: str | None = None
    width: int | None = None
    height: int | None = None
    token_estimate: int | None = None
    attached: bool
    path: str | None = None
    count: int | None = None
    remainder: str | None = None
    text: str | None = None
    bytes: int | None = None
    message: str | None = None
    mime: str


class ImageAttachBytesParams(RequestParams):
    session_id: str
    profile: str | None = None
    content_base64: str | None = None
    data: str | None = None
    filename: str | None = None
    ext: str | None = None


class ImageAttachParams(RequestParams):
    session_id: str
    profile: str | None = None
    path: str


class ImageDetachParams(RequestParams):
    session_id: str
    profile: str | None = None
    path: str


class ImageDetachResult(IncomingModel):
    detached: bool
    count: int


class ImageGenerateParams(RequestParams):
    prompt: str | None = None
    aspect_ratio: str | None = None
    probe: Any = None
    max_bytes: int | None = None


class ImageGenerateResult(IncomingModel):
    available: bool
    success: bool | None = None
    image: str | None = None
    image_data: str | None = None
    error: str | None = None


class ImageRenderParams(RequestParams):
    path: str
    cols: int
    rows: int
    graphics: bool = False
    terminal: Literal["kitty", "unicode"] = "unicode"


class ImageRenderResult(IncomingModel):
    mode: Literal["kitty", "unicode", "off"]
    cols: int | None = None
    rows: int | None = None
    color: str | None = None
    transmit: str | None = None
    placeholder: Annotated[list[str] | None, Field(title="Placeholder")] = None
    cells: Annotated[list[list[list[int]]] | None, Field(title="Cells")] = None
