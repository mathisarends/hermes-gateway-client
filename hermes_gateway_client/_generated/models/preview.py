# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field


class PreviewClosePayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    url: Annotated[str, Field(title="Url")] = ""


class PreviewOpenPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    url: Annotated[str, Field(title="Url")]
    label: Annotated[str, Field(title="Label")] = ""


class PreviewRestartParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    url: Annotated[str, Field(title="Url")]
    cwd: Annotated[str | None, Field(title="Cwd")] = None
    context: Annotated[str | None, Field(title="Context")] = None


class PreviewRestartProgressPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    task_id: Annotated[str, Field(title="Task Id")]
    text: Annotated[str, Field(title="Text")]
    level: Annotated[str | None, Field(title="Level")] = None


class PreviewVaultOperation(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    operation: Annotated[Literal["open", "evaluate", "close"], Field(title="Operation")]
    target: Annotated[str | None, Field(title="Target")] = None
    expression: Annotated[str | None, Field(title="Expression")] = None


class PreviewActRequestParams(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    action: Annotated[str, Field(title="Action")]
    ref: Annotated[str | None, Field(title="Ref")] = None
    selector: Annotated[str | None, Field(title="Selector")] = None
    text: Annotated[str | None, Field(title="Text")] = None
    key: Annotated[str | None, Field(title="Key")] = None
    submit: Annotated[bool | None, Field(title="Submit")] = None
    full: Annotated[bool | None, Field(title="Full")] = None
    to: Annotated[str | None, Field(title="To")] = None
    amount: Annotated[int | None, Field(title="Amount")] = None
    max: Annotated[int | None, Field(title="Max")] = None
    allow_shortcut: Annotated[bool | None, Field(title="Allow Shortcut")] = None
    vault: PreviewVaultOperation | None = None
