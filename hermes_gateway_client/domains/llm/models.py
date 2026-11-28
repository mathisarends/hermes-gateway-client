# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.rpc import RequestParams


class LlmOneshotParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[str | None, Field(title="Profile")] = None
    template: Annotated[str | None, Field(title="Template")] = None
    instructions: Annotated[str | None, Field(title="Instructions")] = None
    input: Annotated[str | None, Field(title="Input")] = None
    variables: Annotated[dict[str, Any] | None, Field(title="Variables")] = None
    task: Annotated[str | None, Field(title="Task")] = None
    temperature: Annotated[float | None, Field(title="Temperature")] = None
    max_tokens: Annotated[int | None, Field(title="Max Tokens")] = None
    session_id: Annotated[str | None, Field(title="Session Id")] = None


class LlmOneshotResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    text: Annotated[str, Field(title="Text")]
