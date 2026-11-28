# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RequestParams


class CompletePathParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[str | None, Field(title="Profile")] = None
    word: Annotated[str | None, Field(title="Word")] = None
    cwd: Annotated[str | None, Field(title="Cwd")] = None
    session_id: Annotated[str | None, Field(title="Session Id")] = None


class CompleteSlashParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    text: Annotated[str | None, Field(title="Text")] = None
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class CompletionItem(BaseModel):
    model_config = ConfigDict(extra="allow")
    text: Annotated[str, Field(title="Text")]
    display: Annotated[str, Field(title="Display")] = ""
    meta: Annotated[str, Field(title="Meta")] = ""
    kind: Annotated[str | None, Field(title="Kind")] = None


class CompletionItemsResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    items: Annotated[list[CompletionItem] | MISSING, Field(title="Items")] = MISSING


class CompleteSlashResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    items: Annotated[list[CompletionItem] | MISSING, Field(title="Items")] = MISSING
    replace_from: Annotated[int | None, Field(title="Replace From")] = None
