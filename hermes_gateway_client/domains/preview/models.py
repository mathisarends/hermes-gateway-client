# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Literal

from hermes_gateway_client._model import IncomingModel, RequestParams


class PreviewClosePayload(IncomingModel):
    url: str = ""


class PreviewOpenPayload(IncomingModel):
    url: str
    label: str = ""


class PreviewRestartParams(RequestParams):
    session_id: str
    profile: str | None = None
    url: str
    cwd: str | None = None
    context: str | None = None


class PreviewRestartProgressPayload(IncomingModel):
    task_id: str
    text: str
    level: str | None = None


class PreviewVaultOperation(IncomingModel):
    operation: Literal["open", "evaluate", "close"]
    target: str | None = None
    expression: str | None = None


class PreviewActRequestParams(IncomingModel):
    session_id: str
    action: str
    ref: str | None = None
    selector: str | None = None
    text: str | None = None
    key: str | None = None
    submit: bool | None = None
    full: bool | None = None
    to: str | None = None
    amount: int | None = None
    max: int | None = None
    allow_shortcut: bool | None = None
    vault: PreviewVaultOperation | None = None
