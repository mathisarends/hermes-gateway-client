# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.rpc import RequestParams


class PasteCollapseParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    text: Annotated[str | None, Field(title="Text")] = None


class PasteCollapseResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    placeholder: Annotated[str, Field(title="Placeholder")]
    path: Annotated[str, Field(title="Path")]
    lines: Annotated[int, Field(title="Lines")]
