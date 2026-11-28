# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from hermes_gateway_client._model import IncomingModel, RequestParams


class HandoffFailParams(RequestParams):
    session_id: str
    profile: str | None = None
    error: str | None = None


class HandoffFailResult(IncomingModel):
    failed: bool
    state: str


class HandoffRequestParams(RequestParams):
    session_id: str
    profile: str | None = None
    platform: str


class HandoffRequestResult(IncomingModel):
    queued: bool
    session_key: str
    platform: str
    home_name: str


class HandoffStateResult(IncomingModel):
    state: str
    platform: str
    error: str
