# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from ._missing import MISSING


class SkillBrowseItem(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")] = ""
    description: Annotated[str, Field(title="Description")] = ""
    source: Annotated[str, Field(title="Source")] = ""
    trust: Annotated[str | None, Field(title="Trust")] = None
    identifier: Annotated[str | None, Field(title="Identifier")] = None


class SkillCommandRef(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    description: Annotated[str, Field(title="Description")] = ""


class SkillHubHit(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    description: Annotated[str, Field(title="Description")]


class SkillInspectInfo(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str | None, Field(title="Name")] = None
    description: Annotated[str | None, Field(title="Description")] = None
    source: Annotated[str | None, Field(title="Source")] = None
    identifier: Annotated[str | None, Field(title="Identifier")] = None
    tags: Annotated[list[str] | None, Field(title="Tags")] = None
    skill_md_preview: Annotated[str | None, Field(title="Skill Md Preview")] = None


class SkillsAction(
    RootModel[Literal["list", "search", "install", "browse", "inspect"]]
):
    root: Annotated[
        Literal["list", "search", "install", "browse", "inspect"],
        Field(title="SkillsAction"),
    ]


class SkillsManageParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    action: Annotated[
        Literal["list", "search", "install", "browse", "inspect"],
        Field(title="SkillsAction"),
    ] = "list"
    query: Annotated[str | None, Field(title="Query")] = None
    page: Annotated[int | None, Field(title="Page")] = None
    page_size: Annotated[int | None, Field(title="Page Size")] = None


class SkillsManageResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    skills: Annotated[dict[str, list[str]] | None, Field(title="Skills")] = None
    results: Annotated[list[SkillHubHit] | None, Field(title="Results")] = None
    installed: Annotated[bool | None, Field(title="Installed")] = None
    name: Annotated[str | None, Field(title="Name")] = None
    items: Annotated[list[SkillBrowseItem] | None, Field(title="Items")] = None
    page: Annotated[int | None, Field(title="Page")] = None
    total_pages: Annotated[int | None, Field(title="Total Pages")] = None
    total: Annotated[int | None, Field(title="Total")] = None
    info: SkillInspectInfo | None = None


class SkillsReloadDiff(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    added: Annotated[list[SkillCommandRef] | MISSING, Field(title="Added")] = MISSING
    removed: Annotated[list[SkillCommandRef] | MISSING, Field(title="Removed")] = (
        MISSING
    )
    unchanged: Annotated[list[str] | MISSING, Field(title="Unchanged")] = MISSING
    total: Annotated[int, Field(title="Total")] = 0
    commands: Annotated[int, Field(title="Commands")] = 0


class SkillsReloadParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class SkillsReloadResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    output: Annotated[str, Field(title="Output")]
    result: SkillsReloadDiff
