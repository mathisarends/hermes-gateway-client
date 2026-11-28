# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Any

from hermes_gateway_client._model import IncomingModel, RequestParams


class WorkerExecution(IncomingModel):
    execution_id: str
    session_id: str
    kind: str
    owner_epoch: int
    generation: int
    status: str
    last_sequence: int


class WorkerPersistParams(RequestParams):
    profile_id: str
    session_id: str
    execution_id: str
    generation: int
    pid: int
    birth: float
    secret: str
    epoch: int
    sequence: int
    operation: str
    payload: dict[str, Any]


class WorkerPersistResult(IncomingModel):
    pass


class WorkerRegisterParams(RequestParams):
    profile_id: str
    session_id: str
    execution_id: str
    generation: int
    pid: int
    birth: float
    secret: str
    kind: str


class WorkerScopeParams(RequestParams):
    profile_id: str
    session_id: str
    execution_id: str
    generation: int
    pid: int
    birth: float
    secret: str
