# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any

from pydantic import BaseModel, ConfigDict, Field

from .shared import ToolLabel


class ToolGeneratingPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]


class ToolOutputRiskPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    tool_id: Annotated[str, Field(title="Tool Id")]
    name: Annotated[str, Field(title="Name")]
    risk: Annotated[str, Field(title="Risk")]
    findings: Annotated[list[str], Field(title="Findings")]
    redacted: Annotated[bool, Field(title="Redacted")]


class ToolProgressPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    tool_id: Annotated[str, Field(title="Tool Id")]
    name: Annotated[str, Field(title="Name")]
    progress: Annotated[float, Field(title="Progress")]
    total: Annotated[float | None, Field(title="Total")] = None
    percent: Annotated[int | None, Field(title="Percent")] = None
    message: Annotated[str | None, Field(title="Message")] = None


class ToolStartPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    tool_id: Annotated[str, Field(title="Tool Id")]
    name: Annotated[str, Field(title="Name")]
    context: Annotated[str | None, Field(title="Context")] = None
    args: Annotated[dict[str, Any] | None, Field(title="Args")] = None
    args_text: Annotated[str | None, Field(title="Args Text")] = None
    preview: Annotated[str | None, Field(title="Preview")] = None
    labels: Annotated[list[ToolLabel] | None, Field(title="Labels")] = None


class ToolCompletePayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    tool_id: Annotated[str, Field(title="Tool Id")]
    name: Annotated[str, Field(title="Name")]
    args: Annotated[dict[str, Any] | None, Field(title="Args")] = None
    duration_s: Annotated[float | None, Field(title="Duration S")] = None
    result: Annotated[Any, Field(title="Result")] = None
    summary: Annotated[str | None, Field(title="Summary")] = None
    result_text: Annotated[str | None, Field(title="Result Text")] = None
    inline_diff: Annotated[str | None, Field(title="Inline Diff")] = None
    todos: Annotated[list[Any] | None, Field(title="Todos")] = None
    revision: Annotated[int | None, Field(title="Revision")] = None
    labels: Annotated[list[ToolLabel] | None, Field(title="Labels")] = None
    image_path: Annotated[str | None, Field(title="Image Path")] = None
