# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.rpc import RequestParams


class PdfAttachParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    path: Annotated[str | None, Field(title="Path")] = None
    content_base64: Annotated[str | None, Field(title="Content Base64")] = None
    data: Annotated[str | None, Field(title="Data")] = None
    filename: Annotated[str | None, Field(title="Filename")] = None
    first_page: Annotated[int | None, Field(title="First Page")] = None
    last_page: Annotated[int | None, Field(title="Last Page")] = None


class PdfPage(BaseModel):
    model_config = ConfigDict(extra="allow")
    name: Annotated[str | None, Field(title="Name")] = None
    width: Annotated[int | None, Field(title="Width")] = None
    height: Annotated[int | None, Field(title="Height")] = None
    token_estimate: Annotated[int | None, Field(title="Token Estimate")] = None
    path: Annotated[str, Field(title="Path")]
    page: Annotated[int, Field(title="Page")]


class PdfAttachResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    attached: Annotated[bool, Field(title="Attached")]
    filename: Annotated[str, Field(title="Filename")]
    pages_attached: Annotated[int, Field(title="Pages Attached")]
    pages: Annotated[list[PdfPage], Field(title="Pages")]
    count: Annotated[int, Field(title="Count")]
    text: Annotated[str, Field(title="Text")]
