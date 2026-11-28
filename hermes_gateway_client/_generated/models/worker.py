# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any

from pydantic import BaseModel, ConfigDict, Field


class WorkerExecution(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    execution_id: Annotated[str, Field(title="Execution Id")]
    session_id: Annotated[str, Field(title="Session Id")]
    kind: Annotated[str, Field(title="Kind")]
    owner_epoch: Annotated[int, Field(title="Owner Epoch")]
    generation: Annotated[int, Field(title="Generation")]
    status: Annotated[str, Field(title="Status")]
    last_sequence: Annotated[int, Field(title="Last Sequence")]


class WorkerPersistParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile_id: Annotated[str, Field(title="Profile Id")]
    session_id: Annotated[str, Field(title="Session Id")]
    execution_id: Annotated[str, Field(title="Execution Id")]
    generation: Annotated[int, Field(title="Generation")]
    pid: Annotated[int, Field(title="Pid")]
    birth: Annotated[float, Field(title="Birth")]
    secret: Annotated[str, Field(title="Secret")]
    epoch: Annotated[int, Field(title="Epoch")]
    sequence: Annotated[int, Field(title="Sequence")]
    operation: Annotated[str, Field(title="Operation")]
    payload: Annotated[dict[str, Any], Field(title="Payload")]


class WorkerPersistResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )


class WorkerRegisterParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile_id: Annotated[str, Field(title="Profile Id")]
    session_id: Annotated[str, Field(title="Session Id")]
    execution_id: Annotated[str, Field(title="Execution Id")]
    generation: Annotated[int, Field(title="Generation")]
    pid: Annotated[int, Field(title="Pid")]
    birth: Annotated[float, Field(title="Birth")]
    secret: Annotated[str, Field(title="Secret")]
    kind: Annotated[str, Field(title="Kind")]


class WorkerScopeParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile_id: Annotated[str, Field(title="Profile Id")]
    session_id: Annotated[str, Field(title="Session Id")]
    execution_id: Annotated[str, Field(title="Execution Id")]
    generation: Annotated[int, Field(title="Generation")]
    pid: Annotated[int, Field(title="Pid")]
    birth: Annotated[float, Field(title="Birth")]
    secret: Annotated[str, Field(title="Secret")]
