# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from ._missing import MISSING
from .shared import SessionLiveInfo


class CanonicalConfigSetParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    key: Annotated[str, Field(title="Key")]
    value: Annotated[Any, Field(title="Value")] = None
    confirm_expensive_model: Annotated[
        bool | None, Field(title="Confirm Expensive Model")
    ] = None
    scope: Annotated[Literal["session", "global"] | None, Field(title="Scope")] = None


class ConfigGetParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    key: Annotated[str, Field(title="Key")]
    cwd: Annotated[str | None, Field(title="Cwd")] = None
    session_id: Annotated[str | None, Field(title="Session Id")] = None


class ConfigProviderRef(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    label: Annotated[str, Field(title="Label")]
    aliases: Annotated[list[str] | MISSING, Field(title="Aliases")] = MISSING
    authenticated: Annotated[bool, Field(title="Authenticated")] = False


class ConfigSection(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    title: Annotated[str, Field(title="Title")]
    rows: Annotated[list[list[str]] | MISSING, Field(title="Rows")] = MISSING


class ConfigSetParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    key: Annotated[str, Field(title="Key")]
    value: Annotated[Any, Field(title="Value")] = ""
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    scope: Annotated[str | None, Field(title="Scope")] = None
    confirm_expensive_model: Annotated[bool, Field(title="Confirm Expensive Model")] = (
        False
    )


class ConfigShowParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None


class ConfigShowResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    sections: Annotated[list[ConfigSection] | MISSING, Field(title="Sections")] = (
        MISSING
    )


class CanonicalConfigGetResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    value: Annotated[str | None, Field(title="Value")] = None
    display: Annotated[str | None, Field(title="Display")] = None
    tool_progress: Annotated[str | None, Field(title="Tool Progress")] = None
    model: Annotated[str | None, Field(title="Model")] = None
    provider: Annotated[str | None, Field(title="Provider")] = None
    providers: Annotated[list[ConfigProviderRef] | None, Field(title="Providers")] = (
        None
    )
    home: Annotated[str | None, Field(title="Home")] = None
    cwd: Annotated[str | None, Field(title="Cwd")] = None
    branch: Annotated[str | None, Field(title="Branch")] = None
    config: Annotated[dict[str, Any] | None, Field(title="Config")] = None
    prompt: Annotated[str | None, Field(title="Prompt")] = None
    mtime: Annotated[float | None, Field(title="Mtime")] = None
    mcp_rev: Annotated[str | None, Field(title="Mcp Rev")] = None
    key: Annotated[str | None, Field(title="Key")] = None
    scope: Annotated[str | None, Field(title="Scope")] = None
    options: Annotated[
        list[Literal["normal", "fast", "auto", "cold", "ultrafast"]] | None,
        Field(title="Options"),
    ] = None


class ConfigGetResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    value: Annotated[str | None, Field(title="Value")] = None
    display: Annotated[str | None, Field(title="Display")] = None
    tool_progress: Annotated[str | None, Field(title="Tool Progress")] = None
    model: Annotated[str | None, Field(title="Model")] = None
    provider: Annotated[str | None, Field(title="Provider")] = None
    providers: Annotated[list[ConfigProviderRef] | None, Field(title="Providers")] = (
        None
    )
    home: Annotated[str | None, Field(title="Home")] = None
    cwd: Annotated[str | None, Field(title="Cwd")] = None
    branch: Annotated[str | None, Field(title="Branch")] = None
    config: Annotated[dict[str, Any] | None, Field(title="Config")] = None
    prompt: Annotated[str | None, Field(title="Prompt")] = None
    mtime: Annotated[float | None, Field(title="Mtime")] = None
    mcp_rev: Annotated[str | None, Field(title="Mcp Rev")] = None


class ConfigSetResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    key: Annotated[str, Field(title="Key")]
    value: Annotated[str | bool | None, Field(title="Value")] = None
    warning: Annotated[str | None, Field(title="Warning")] = None
    confirm_required: Annotated[bool | None, Field(title="Confirm Required")] = None
    confirm_message: Annotated[str | None, Field(title="Confirm Message")] = None
    scope: Annotated[str | None, Field(title="Scope")] = None
    deferred: Annotated[bool | None, Field(title="Deferred")] = None
    tool_progress: Annotated[str | None, Field(title="Tool Progress")] = None
    cwd: Annotated[str | None, Field(title="Cwd")] = None
    branch: Annotated[str | None, Field(title="Branch")] = None
    history_reset: Annotated[bool | None, Field(title="History Reset")] = None
    info: SessionLiveInfo | None = None
