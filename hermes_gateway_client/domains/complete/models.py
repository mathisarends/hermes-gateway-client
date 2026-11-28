# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import Field

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams


class CompletePathParams(RequestParams):
    profile: str | None = None
    word: str | None = None
    cwd: str | None = None
    session_id: str | None = None


class CompleteSlashParams(RequestParams):
    text: str | None = None
    session_id: str | None = None
    profile: str | None = None


class CompletionItem(IncomingModel):
    text: str
    display: str = ""
    meta: str = ""
    kind: str | None = None


class CompletionItemsResult(IncomingModel):
    items: Annotated[list[CompletionItem] | MISSING, Field(title="Items")] = MISSING


class CompleteSlashResult(IncomingModel):
    items: Annotated[list[CompletionItem] | MISSING, Field(title="Items")] = MISSING
    replace_from: int | None = None
