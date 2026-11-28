# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RequestParams


class AgentProcessRow(BaseModel):
    model_config = ConfigDict(extra="allow")
    session_id: Annotated[str, Field(title="Session Id")]
    command: Annotated[str, Field(title="Command")]
    status: Annotated[str, Field(title="Status")]
    uptime: Annotated[int, Field(title="Uptime")]


class AgentsListParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[str | None, Field(title="Profile")] = None


class AgentsListResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    processes: Annotated[list[AgentProcessRow] | MISSING, Field(title="Processes")] = (
        MISSING
    )
