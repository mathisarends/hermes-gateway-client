# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any

from pydantic import Field

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams


class LearningAxis(IncomingModel):
    start: str
    end: str


class LearningDetailResult(IncomingModel):
    ok: bool
    message: str | None = None
    kind: str | None = None
    id: str | None = None
    label: str | None = None
    content: str | None = None


class LearningEditParams(RequestParams):
    id: str | None = None
    content: str | None = None


class LearningFrame(IncomingModel):
    reveal: float
    date: str
    visible: int
    grid: Annotated[list[list[Any]], Field(title="Grid")]
    labels: Annotated[list[dict[str, Any]] | MISSING, Field(title="Labels")] = MISSING


class LearningFramesParams(RequestParams):
    cols: int | None = None
    rows: int | None = None
    frames: int | None = None


class LearningLegendItem(IncomingModel):
    glyph: str
    label: str
    style: str | None = None
    color: str | None = None


class LearningMutationResult(IncomingModel):
    ok: bool
    message: str | None = None


class LearningNodeParams(RequestParams):
    id: str | None = None


class LearningNodeRow(IncomingModel):
    id: str
    glyph: str
    label: str
    fullLabel: str
    meta: str
    body: str
    style: str


class LearningBucketRow(IncomingModel):
    index: int
    label: str
    date: str
    skills: int
    memories: int
    total: int
    category: str | None = None
    color: str | None = None
    nodes: Annotated[list[LearningNodeRow], Field(title="Nodes")]


class LearningFramesResult(IncomingModel):
    frames: Annotated[list[LearningFrame], Field(title="Frames")]
    legend: Annotated[list[LearningLegendItem], Field(title="Legend")]
    categories: Annotated[list[LearningLegendItem], Field(title="Categories")]
    buckets: Annotated[list[LearningBucketRow], Field(title="Buckets")]
    summary: Annotated[list[str], Field(title="Summary")]
    axis: LearningAxis
    count: int
    cols: int
    rows: int
