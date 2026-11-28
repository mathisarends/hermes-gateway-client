# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field


class MoaAggregatingPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    aggregator: Annotated[str, Field(title="Aggregator")]


class MoaPhasePayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    phase: Annotated[str, Field(title="Phase")]
    refs_done: Annotated[int | None, Field(title="Refs Done")] = None
    refs_total: Annotated[int | None, Field(title="Refs Total")] = None
    aggregator: Annotated[str | None, Field(title="Aggregator")] = None


class MoaProgressPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    label: Annotated[str, Field(title="Label")]
    refs_done: Annotated[int, Field(title="Refs Done")]
    refs_total: Annotated[int, Field(title="Refs Total")]


class MoaReferencePayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    label: Annotated[str, Field(title="Label")]
    text: Annotated[str, Field(title="Text")]
    index: Annotated[int | None, Field(title="Index")] = None
    count: Annotated[int | None, Field(title="Count")] = None
