# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any

from pydantic import Field

from hermes_gateway_client._model import IncomingModel, RequestParams


class LlmOneshotParams(RequestParams):
    profile: str | None = None
    template: str | None = None
    instructions: str | None = None
    input: str | None = None
    variables: Annotated[dict[str, Any] | None, Field(title="Variables")] = None
    task: str | None = None
    temperature: float | None = None
    max_tokens: int | None = None
    session_id: str | None = None


class LlmOneshotResult(IncomingModel):
    text: str
