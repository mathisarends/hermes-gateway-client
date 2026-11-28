# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams


class SkillBrowseItem(IncomingModel):
    name: str = ""
    description: str = ""
    source: str = ""
    trust: str | None = None
    identifier: str | None = None


class SkillCommandRef(IncomingModel):
    name: str
    description: str = ""


class SkillHubHit(IncomingModel):
    name: str
    description: str


class SkillInspectInfo(IncomingModel):
    name: str | None = None
    description: str | None = None
    source: str | None = None
    identifier: str | None = None
    tags: Annotated[list[str] | None, Field(title="Tags")] = None
    skill_md_preview: str | None = None


class SkillsAction(
    RootModel[Literal["list", "search", "install", "browse", "inspect"]]
):
    root: Annotated[
        Literal["list", "search", "install", "browse", "inspect"],
        Field(title="SkillsAction"),
    ]


class SkillsManageParams(RequestParams):
    profile: str | None = None
    action: Annotated[
        Literal["list", "search", "install", "browse", "inspect"],
        Field(title="SkillsAction"),
    ] = "list"
    query: str | None = None
    page: int | None = None
    page_size: int | None = None


class SkillsManageResult(IncomingModel):
    skills: Annotated[dict[str, list[str]] | None, Field(title="Skills")] = None
    results: Annotated[list[SkillHubHit] | None, Field(title="Results")] = None
    installed: bool | None = None
    name: str | None = None
    items: Annotated[list[SkillBrowseItem] | None, Field(title="Items")] = None
    page: int | None = None
    total_pages: int | None = None
    total: int | None = None
    info: SkillInspectInfo | None = None


class SkillsReloadDiff(IncomingModel):
    added: Annotated[list[SkillCommandRef] | MISSING, Field(title="Added")] = MISSING
    removed: Annotated[list[SkillCommandRef] | MISSING, Field(title="Removed")] = (
        MISSING
    )
    unchanged: Annotated[list[str] | MISSING, Field(title="Unchanged")] = MISSING
    total: int = 0
    commands: int = 0


class SkillsReloadParams(RequestParams):
    session_id: str | None = None
    profile: str | None = None


class SkillsReloadResult(IncomingModel):
    output: str
    result: SkillsReloadDiff
