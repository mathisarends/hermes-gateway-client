# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import Field

from hermes_gateway_client._model import IncomingModel, RequestParams


class PdfAttachParams(RequestParams):
    session_id: str
    profile: str | None = None
    path: str | None = None
    content_base64: str | None = None
    data: str | None = None
    filename: str | None = None
    first_page: int | None = None
    last_page: int | None = None


class PdfPage(IncomingModel):
    name: str | None = None
    width: int | None = None
    height: int | None = None
    token_estimate: int | None = None
    path: str
    page: int


class PdfAttachResult(IncomingModel):
    attached: bool
    filename: str
    pages_attached: int
    pages: Annotated[list[PdfPage], Field(title="Pages")]
    count: int
    text: str
