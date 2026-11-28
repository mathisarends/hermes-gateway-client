# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any

from pydantic import BaseModel, ConfigDict, Field


class SecretRequestParams(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    env_var: Annotated[str, Field(title="Env Var")]
    prompt: Annotated[str, Field(title="Prompt")]
    metadata: Annotated[dict[str, Any] | None, Field(title="Metadata")] = None
