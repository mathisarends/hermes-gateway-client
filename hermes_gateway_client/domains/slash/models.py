# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.rpc import RequestParams


class SlashExecParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    session_id: Annotated[str, Field(title="Session Id")]
    command: Annotated[str, Field(title="Command")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class SlashExecResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    output: Annotated[str | None, Field(title="Output")] = None
    warning: Annotated[str | None, Field(title="Warning")] = None
    type: Literal["exec", "alias", "plugin", "send", "skill", "prefill"] | None = None
    target: Annotated[str | None, Field(title="Target")] = None
    message: Annotated[str | None, Field(title="Message")] = None
    notice: Annotated[str | None, Field(title="Notice")] = None
    display: Annotated[str | None, Field(title="Display")] = None
    name: Annotated[str | None, Field(title="Name")] = None
    status: Annotated[str | None, Field(title="Status")] = None
