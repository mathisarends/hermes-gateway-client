# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Literal

from hermes_gateway_client._model import IncomingModel, RequestParams


class SlashExecParams(RequestParams):
    session_id: str
    command: str
    profile: str | None = None


class SlashExecResult(IncomingModel):
    output: str | None = None
    warning: str | None = None
    type: Literal["exec", "alias", "plugin", "send", "skill", "prefill"] | None = None
    target: str | None = None
    message: str | None = None
    notice: str | None = None
    display: str | None = None
    name: str | None = None
    status: str | None = None
