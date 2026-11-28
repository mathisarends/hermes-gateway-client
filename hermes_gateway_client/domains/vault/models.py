# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams


class VaultAddParams(RequestParams):
    profile: str | None = None
    kind: Literal["login", "payment", "address"] | None = None
    label: str | None = None
    origin: str | None = None
    secret: Annotated[dict[str, Any] | None, Field(title="Secret")] = None


class VaultAddResult(IncomingModel):
    id: str


class VaultCodeRequestParams(IncomingModel):
    session_id: str
    site: str | None = None
    hint: str | None = None


class VaultItem(IncomingModel):
    id: str
    kind: str
    label: str
    origin: str | None = None
    created_at: str = ""
    identifier: str | None = None
    identifier_type: str | None = None
    has_otp: bool | None = None
    allowed_origins: Annotated[list[str] | None, Field(title="Allowed Origins")] = None
    backend: str


class VaultKind(RootModel[Literal["login", "payment", "address"]]):
    root: Annotated[Literal["login", "payment", "address"], Field(title="VaultKind")]


class VaultListResult(IncomingModel):
    items: Annotated[list[VaultItem] | MISSING, Field(title="Items")] = MISSING


class VaultLockParams(RequestParams):
    profile: str | None = None
    name: str | None = None


class VaultLockResult(IncomingModel):
    locked: bool = True


class VaultPreviewFillParams(RequestParams):
    profile: str | None = None
    handle: str
    target: str


class VaultPreviewFillResult(IncomingModel):
    success: bool
    filled_fields: int | None = None
    origin: str | None = None
    error: str | None = None
    error_type: str | None = None


class VaultRemoveParams(RequestParams):
    profile: str | None = None
    id: str | None = None


class VaultRemoveResult(IncomingModel):
    removed: bool


class VaultSaveLoginRequestParams(IncomingModel):
    session_id: str
    origin: str
    site: str


class VaultSource(IncomingModel):
    name: str
    display_name: str
    enabled: bool
    needs_unlock: bool
    unlocked: bool
    installed: bool


class VaultSourceSetParams(RequestParams):
    profile: str | None = None
    name: str | None = None
    enabled: bool | None = None


class VaultSourceSetResult(IncomingModel):
    name: str
    enabled: bool


class VaultSourcesResult(IncomingModel):
    sources: Annotated[list[VaultSource] | MISSING, Field(title="Sources")] = MISSING


class VaultUnlockParams(RequestParams):
    profile: str | None = None
    name: str | None = None
    password: str | None = None


class VaultUnlockRequestParams(IncomingModel):
    session_id: str
    backend: str
    display_name: str


class VaultUnlockResult(IncomingModel):
    name: str
    unlocked: bool = True
