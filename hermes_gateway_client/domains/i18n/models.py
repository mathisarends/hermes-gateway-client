# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._model import IncomingModel, RequestParams


class I18nCatalogParams(RequestParams):
    profile: str | None = None
    lang: str
    surface: Annotated[
        Literal["core", "tui", "desktop"], Field(title="LocaleSurface")
    ] = "core"


class I18nCatalogResult(IncomingModel):
    lang: str
    surface: Annotated[Literal["core", "tui", "desktop"], Field(title="LocaleSurface")]
    messages: dict[str, str]


class LanguageOption(IncomingModel):
    id: str
    endonym: str
    rtl: bool
    source: str
    surfaces: Annotated[
        list[Literal["core", "tui", "desktop"]], Field(title="Surfaces")
    ]


class LocaleSurface(RootModel[Literal["core", "tui", "desktop"]]):
    root: Annotated[Literal["core", "tui", "desktop"], Field(title="LocaleSurface")]


class I18nLanguagesResult(IncomingModel):
    languages: Annotated[list[LanguageOption], Field(title="Languages")]
