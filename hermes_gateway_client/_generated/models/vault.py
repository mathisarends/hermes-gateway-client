# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from ._missing import MISSING


class VaultAddParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    kind: Literal["login", "payment", "address"] | None = None
    label: Annotated[str | None, Field(title="Label")] = None
    origin: Annotated[str | None, Field(title="Origin")] = None
    secret: Annotated[dict[str, Any] | None, Field(title="Secret")] = None


class VaultAddResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]


class VaultCodeRequestParams(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    site: Annotated[str | None, Field(title="Site")] = None
    hint: Annotated[str | None, Field(title="Hint")] = None


class VaultItem(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    kind: Annotated[str, Field(title="Kind")]
    label: Annotated[str, Field(title="Label")]
    origin: Annotated[str | None, Field(title="Origin")] = None
    created_at: Annotated[str, Field(title="Created At")] = ""
    identifier: Annotated[str | None, Field(title="Identifier")] = None
    identifier_type: Annotated[str | None, Field(title="Identifier Type")] = None
    has_otp: Annotated[bool | None, Field(title="Has Otp")] = None
    allowed_origins: Annotated[list[str] | None, Field(title="Allowed Origins")] = None
    backend: Annotated[str, Field(title="Backend")]


class VaultKind(RootModel[Literal["login", "payment", "address"]]):
    root: Annotated[Literal["login", "payment", "address"], Field(title="VaultKind")]


class VaultListResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    items: Annotated[list[VaultItem] | MISSING, Field(title="Items")] = MISSING


class VaultLockParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str | None, Field(title="Name")] = None


class VaultLockResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    locked: Annotated[bool, Field(title="Locked")] = True


class VaultPreviewFillParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    handle: Annotated[str, Field(title="Handle")]
    target: Annotated[str, Field(title="Target")]


class VaultPreviewFillResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    success: Annotated[bool, Field(title="Success")]
    filled_fields: Annotated[int | None, Field(title="Filled Fields")] = None
    origin: Annotated[str | None, Field(title="Origin")] = None
    error: Annotated[str | None, Field(title="Error")] = None
    error_type: Annotated[str | None, Field(title="Error Type")] = None


class VaultRemoveParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    id: Annotated[str | None, Field(title="Id")] = None


class VaultRemoveResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    removed: Annotated[bool, Field(title="Removed")]


class VaultSaveLoginRequestParams(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    origin: Annotated[str, Field(title="Origin")]
    site: Annotated[str, Field(title="Site")]


class VaultSource(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    display_name: Annotated[str, Field(title="Display Name")]
    enabled: Annotated[bool, Field(title="Enabled")]
    needs_unlock: Annotated[bool, Field(title="Needs Unlock")]
    unlocked: Annotated[bool, Field(title="Unlocked")]
    installed: Annotated[bool, Field(title="Installed")]


class VaultSourceSetParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str | None, Field(title="Name")] = None
    enabled: Annotated[bool | None, Field(title="Enabled")] = None


class VaultSourceSetResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    enabled: Annotated[bool, Field(title="Enabled")]


class VaultSourcesResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    sources: Annotated[list[VaultSource] | MISSING, Field(title="Sources")] = MISSING


class VaultUnlockParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    name: Annotated[str | None, Field(title="Name")] = None
    password: Annotated[str | None, Field(title="Password")] = None


class VaultUnlockRequestParams(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    backend: Annotated[str, Field(title="Backend")]
    display_name: Annotated[str, Field(title="Display Name")]


class VaultUnlockResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    unlocked: Annotated[bool, Field(title="Unlocked")] = True
