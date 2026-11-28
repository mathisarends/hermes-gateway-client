# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from hermes_gateway_client._model import IncomingModel


class MoaAggregatingPayload(IncomingModel):
    aggregator: str


class MoaPhasePayload(IncomingModel):
    phase: str
    refs_done: int | None = None
    refs_total: int | None = None
    aggregator: str | None = None


class MoaProgressPayload(IncomingModel):
    label: str
    refs_done: int
    refs_total: int


class MoaReferencePayload(IncomingModel):
    label: str
    text: str
    index: int | None = None
    count: int | None = None
