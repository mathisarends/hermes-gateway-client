# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RequestParams


class ArgumentMode(RootModel[Literal["options", "text", "mixed"]]):
    root: Annotated[Literal["options", "text", "mixed"], Field(title="ArgumentMode")]


class CommandCatalogMeta(BaseModel):
    model_config = ConfigDict(extra="allow")
    argument_mode: Literal["options", "text", "mixed"] | None = None
    desktop: Annotated[str | None, Field(title="Desktop")] = None
    desktop_subcommands: Annotated[
        list[str] | None, Field(title="Desktop Subcommands")
    ] = None


class CommandCategory(BaseModel):
    model_config = ConfigDict(extra="allow")
    name: Annotated[str, Field(title="Name")]
    pairs: Annotated[list[list[str]] | MISSING, Field(title="Pairs")] = MISSING


class CommandsCatalogParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class SkillCatalogEntry(BaseModel):
    model_config = ConfigDict(extra="allow")
    usage: Annotated[int, Field(title="Usage")] = 0
    origin: Annotated[str, Field(title="Origin")] = "local"


class CommandsCatalogResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    pairs: Annotated[list[list[str]] | MISSING, Field(title="Pairs")] = MISSING
    sub: Annotated[dict[str, list[str]] | MISSING, Field(title="Sub")] = MISSING
    canon: Annotated[dict[str, str] | MISSING, Field(title="Canon")] = MISSING
    commands: Annotated[
        dict[str, CommandCatalogMeta] | MISSING, Field(title="Commands")
    ] = MISSING
    categories: Annotated[
        list[CommandCategory] | MISSING, Field(title="Categories")
    ] = MISSING
    skills: Annotated[dict[str, SkillCatalogEntry] | MISSING, Field(title="Skills")] = (
        MISSING
    )
    skill_count: Annotated[int, Field(title="Skill Count")] = 0
    warning: Annotated[str, Field(title="Warning")] = ""
    plugin_discovery_error: Annotated[str, Field(title="Plugin Discovery Error")] = ""
    plugin_commands: Annotated[
        dict[str, str] | MISSING, Field(title="Plugin Commands")
    ] = MISSING
