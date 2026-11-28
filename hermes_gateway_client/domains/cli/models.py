# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.rpc import RequestParams


class CliExecParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    argv: Annotated[list[str], Field(title="Argv")]
    timeout: Annotated[int | None, Field(title="Timeout")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class CliExecResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    blocked: Annotated[bool, Field(title="Blocked")]
    code: Annotated[int, Field(title="Code")]
    output: Annotated[str, Field(title="Output")]
    hint: Annotated[str | None, Field(title="Hint")] = None
