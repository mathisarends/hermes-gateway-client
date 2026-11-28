# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.rpc import RequestParams


class ProjectFacts(BaseModel):
    model_config = ConfigDict(extra="allow")
    root: Annotated[str, Field(title="Root")]
    manifests: Annotated[list[str], Field(title="Manifests")]
    packageManagers: Annotated[list[str], Field(title="Packagemanagers")]
    verifyCommands: Annotated[list[str], Field(title="Verifycommands")]
    contextFiles: Annotated[list[str], Field(title="Contextfiles")]


class ProjectFactsParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[str | None, Field(title="Profile")] = None
    cwd: Annotated[str | None, Field(title="Cwd")] = None


class ProjectFactsResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    facts: ProjectFacts | None = None
