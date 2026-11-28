# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.domains.shared.models import CanonicalSessionRef
from hermes_gateway_client.rpc import RequestParams


class A2aForwardParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    agent: Annotated[str, Field(title="Agent")]
    tenant: Annotated[str, Field(title="Tenant")]
    peer: Annotated[str, Field(title="Peer")]
    context_id: Annotated[str, Field(title="Context Id")]
    input_id: Annotated[str, Field(title="Input Id")]
    text: Annotated[str, Field(title="Text")]


class A2aForwardResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    admission_id: Annotated[str, Field(title="Admission Id")]
    ref: CanonicalSessionRef
    sequence: Annotated[int, Field(title="Sequence")]
    status: Annotated[
        Literal["queued", "started", "unknown", "terminal"], Field(title="Status")
    ]
    outcome: Annotated[str | None, Field(title="Outcome")]
    authority_epoch: Annotated[int, Field(title="Authority Epoch")]
    execution_generation: Annotated[int | None, Field(title="Execution Generation")]
    session_id: Annotated[str, Field(title="Session Id")]
    result: Annotated[Any, Field(title="Result")]
