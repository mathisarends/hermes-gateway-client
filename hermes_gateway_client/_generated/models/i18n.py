# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel


class I18nCatalogParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    lang: Annotated[str, Field(title="Lang")]
    surface: Annotated[
        Literal["core", "tui", "desktop"], Field(title="LocaleSurface")
    ] = "core"


class I18nCatalogResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    lang: Annotated[str, Field(title="Lang")]
    surface: Annotated[Literal["core", "tui", "desktop"], Field(title="LocaleSurface")]
    messages: Annotated[dict[str, str], Field(title="Messages")]


class LanguageOption(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    endonym: Annotated[str, Field(title="Endonym")]
    rtl: Annotated[bool, Field(title="Rtl")]
    source: Annotated[str, Field(title="Source")]
    surfaces: Annotated[
        list[Literal["core", "tui", "desktop"]], Field(title="Surfaces")
    ]


class LocaleSurface(RootModel[Literal["core", "tui", "desktop"]]):
    root: Annotated[Literal["core", "tui", "desktop"], Field(title="LocaleSurface")]


class I18nLanguagesResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    languages: Annotated[list[LanguageOption], Field(title="Languages")]
