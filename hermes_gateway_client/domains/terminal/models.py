# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.rpc import RequestParams


class TerminalClosePayload(BaseModel):
    model_config = ConfigDict(extra="allow")
    process_id: Annotated[str, Field(title="Process Id")]


class TerminalResizeParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    cols: Annotated[int | None, Field(title="Cols")] = None


class TerminalResizeResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    cols: Annotated[int, Field(title="Cols")]
