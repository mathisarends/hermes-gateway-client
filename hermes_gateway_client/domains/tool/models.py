# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any

from pydantic import Field

from hermes_gateway_client._model import IncomingModel
from hermes_gateway_client.domains.models import ToolLabel


class ToolGeneratingPayload(IncomingModel):
    name: str


class ToolOutputRiskPayload(IncomingModel):
    tool_id: str
    name: str
    risk: str
    findings: Annotated[list[str], Field(title="Findings")]
    redacted: bool


class ToolProgressPayload(IncomingModel):
    tool_id: str
    name: str
    progress: float
    total: float | None = None
    percent: int | None = None
    message: str | None = None


class ToolStartPayload(IncomingModel):
    tool_id: str
    name: str
    context: str | None = None
    args: Annotated[dict[str, Any] | None, Field(title="Args")] = None
    args_text: str | None = None
    preview: str | None = None
    labels: Annotated[list[ToolLabel] | None, Field(title="Labels")] = None


class ToolCompletePayload(IncomingModel):
    tool_id: str
    name: str
    args: Annotated[dict[str, Any] | None, Field(title="Args")] = None
    duration_s: float | None = None
    result: Any = None
    summary: str | None = None
    result_text: str | None = None
    inline_diff: str | None = None
    todos: Annotated[list[Any] | None, Field(title="Todos")] = None
    revision: int | None = None
    labels: Annotated[list[ToolLabel] | None, Field(title="Labels")] = None
    image_path: str | None = None
