# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.rpc import RequestParams


class CanonicalShellExecParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    session_id: Annotated[str, Field(title="Session Id")]
    command: Annotated[str, Field(title="Command")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class ShellExecParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    command: Annotated[str, Field(title="Command")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class ShellExecResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    stdout: Annotated[str, Field(title="Stdout")]
    stderr: Annotated[str, Field(title="Stderr")]
    code: Annotated[int, Field(title="Code")]
