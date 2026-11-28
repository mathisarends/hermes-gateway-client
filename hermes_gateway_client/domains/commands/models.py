# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams


class ArgumentMode(RootModel[Literal["options", "text", "mixed"]]):
    root: Annotated[Literal["options", "text", "mixed"], Field(title="ArgumentMode")]


class CommandCatalogMeta(IncomingModel):
    argument_mode: Literal["options", "text", "mixed"] | None = None
    desktop: str | None = None
    desktop_subcommands: Annotated[
        list[str] | None, Field(title="Desktop Subcommands")
    ] = None


class CommandCategory(IncomingModel):
    name: str
    pairs: Annotated[list[list[str]] | MISSING, Field(title="Pairs")] = MISSING


class CommandsCatalogParams(RequestParams):
    session_id: str | None = None
    profile: str | None = None


class SkillCatalogEntry(IncomingModel):
    usage: int = 0
    origin: str = "local"


class CommandsCatalogResult(IncomingModel):
    pairs: Annotated[list[list[str]] | MISSING, Field(title="Pairs")] = MISSING
    sub: dict[str, list[str]] | MISSING = MISSING
    canon: dict[str, str] | MISSING = MISSING
    commands: dict[str, CommandCatalogMeta] | MISSING = MISSING
    categories: Annotated[
        list[CommandCategory] | MISSING, Field(title="Categories")
    ] = MISSING
    skills: dict[str, SkillCatalogEntry] | MISSING = MISSING
    skill_count: int = 0
    warning: str = ""
    plugin_discovery_error: str = ""
    plugin_commands: dict[str, str] | MISSING = MISSING
