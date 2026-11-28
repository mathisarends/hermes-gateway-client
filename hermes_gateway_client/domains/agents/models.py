# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import Field

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams


class AgentProcessRow(IncomingModel):
    session_id: str
    command: str
    status: str
    uptime: int


class AgentsListParams(RequestParams):
    profile: str | None = None


class AgentsListResult(IncomingModel):
    processes: Annotated[list[AgentProcessRow] | MISSING, Field(title="Processes")] = (
        MISSING
    )
