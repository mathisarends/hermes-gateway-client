# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from hermes_gateway_client._model import IncomingModel, RequestParams


class InputDetectDropParams(RequestParams):
    session_id: str
    profile: str | None = None
    text: str | None = None


class InputDetectDropResult(IncomingModel):
    name: str | None = None
    width: int | None = None
    height: int | None = None
    token_estimate: int | None = None
    matched: bool
    is_image: bool | None = None
    path: str | None = None
    count: int | None = None
    text: str | None = None
