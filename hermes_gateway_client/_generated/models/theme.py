# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel


class ThemeApplyRequestParams(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    accent: Annotated[str | None, Field(title="Accent")] = None
    mode: Literal["light", "dark", "system"] | None = None
    layout: Annotated[str | None, Field(title="Layout")] = None


class ThemeMode(RootModel[Literal["light", "dark", "system"]]):
    root: Annotated[Literal["light", "dark", "system"], Field(title="ThemeMode")]


class ThemePickRequestParams(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    picker: Annotated[Literal["accent", "layout"], Field(title="ThemePicker")]


class ThemePicker(RootModel[Literal["accent", "layout"]]):
    root: Annotated[Literal["accent", "layout"], Field(title="ThemePicker")]


class ThemeValues(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    accent: Annotated[str | None, Field(title="Accent")] = None
    mode: Literal["light", "dark", "system"] | None = None
    layout: Annotated[str | None, Field(title="Layout")] = None


class ThemePickResult(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    picked: ThemeValues | None = None
    said: Annotated[str | None, Field(title="Said")] = None
    cancelled: Annotated[bool | None, Field(title="Cancelled")] = None
