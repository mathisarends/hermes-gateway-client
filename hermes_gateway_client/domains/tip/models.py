# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from hermes_gateway_client._model import IncomingModel


class TipShowPayload(IncomingModel):
    selector: str
    text: str
    title: str | None = None
    side: str | None = None
