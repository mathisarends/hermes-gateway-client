# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.domains.shared.models import AdmissionStatus
from hermes_gateway_client.rpc import RequestParams


class KanbanRunParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    board: Annotated[str, Field(title="Board")]
    task_id: Annotated[str, Field(title="Task Id")]
    run_id: Annotated[int, Field(title="Run Id")]
    claim_lock: Annotated[str, Field(title="Claim Lock")]
    db: Annotated[str | None, Field(title="Db")] = None


class KanbanRunResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    session_id: Annotated[str, Field(title="Session Id")]
    receipt: AdmissionStatus
