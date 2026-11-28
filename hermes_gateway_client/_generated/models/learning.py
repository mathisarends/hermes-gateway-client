# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any

from pydantic import BaseModel, ConfigDict, Field

from ._missing import MISSING


class LearningAxis(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    start: Annotated[str, Field(title="Start")]
    end: Annotated[str, Field(title="End")]


class LearningDetailResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    message: Annotated[str | None, Field(title="Message")] = None
    kind: Annotated[str | None, Field(title="Kind")] = None
    id: Annotated[str | None, Field(title="Id")] = None
    label: Annotated[str | None, Field(title="Label")] = None
    content: Annotated[str | None, Field(title="Content")] = None


class LearningEditParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    id: Annotated[str | None, Field(title="Id")] = None
    content: Annotated[str | None, Field(title="Content")] = None


class LearningFrame(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    reveal: Annotated[float, Field(title="Reveal")]
    date: Annotated[str, Field(title="Date")]
    visible: Annotated[int, Field(title="Visible")]
    grid: Annotated[list[list[Any]], Field(title="Grid")]
    labels: Annotated[list[dict[str, Any]] | MISSING, Field(title="Labels")] = MISSING


class LearningFramesParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    cols: Annotated[int | None, Field(title="Cols")] = None
    rows: Annotated[int | None, Field(title="Rows")] = None
    frames: Annotated[int | None, Field(title="Frames")] = None


class LearningLegendItem(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    glyph: Annotated[str, Field(title="Glyph")]
    label: Annotated[str, Field(title="Label")]
    style: Annotated[str | None, Field(title="Style")] = None
    color: Annotated[str | None, Field(title="Color")] = None


class LearningMutationResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]
    message: Annotated[str | None, Field(title="Message")] = None


class LearningNodeParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    id: Annotated[str | None, Field(title="Id")] = None


class LearningNodeRow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    glyph: Annotated[str, Field(title="Glyph")]
    label: Annotated[str, Field(title="Label")]
    fullLabel: Annotated[str, Field(title="Fulllabel")]
    meta: Annotated[str, Field(title="Meta")]
    body: Annotated[str, Field(title="Body")]
    style: Annotated[str, Field(title="Style")]


class LearningBucketRow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    index: Annotated[int, Field(title="Index")]
    label: Annotated[str, Field(title="Label")]
    date: Annotated[str, Field(title="Date")]
    skills: Annotated[int, Field(title="Skills")]
    memories: Annotated[int, Field(title="Memories")]
    total: Annotated[int, Field(title="Total")]
    category: Annotated[str | None, Field(title="Category")] = None
    color: Annotated[str | None, Field(title="Color")] = None
    nodes: Annotated[list[LearningNodeRow], Field(title="Nodes")]


class LearningFramesResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    frames: Annotated[list[LearningFrame], Field(title="Frames")]
    legend: Annotated[list[LearningLegendItem], Field(title="Legend")]
    categories: Annotated[list[LearningLegendItem], Field(title="Categories")]
    buckets: Annotated[list[LearningBucketRow], Field(title="Buckets")]
    summary: Annotated[list[str], Field(title="Summary")]
    axis: LearningAxis
    count: Annotated[int, Field(title="Count")]
    cols: Annotated[int, Field(title="Cols")]
    rows: Annotated[int, Field(title="Rows")]
