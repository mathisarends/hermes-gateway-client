# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import Field

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams
from hermes_gateway_client.domains.models import SessionLiveInfo


class CanonicalConfigSetParams(RequestParams):
    profile: str | None = None
    session_id: str | None = None
    key: str
    value: Any = None
    confirm_expensive_model: bool | None = None
    scope: Literal["session", "global"] | None = None


class ConfigGetParams(RequestParams):
    profile: str | None = None
    key: str
    cwd: str | None = None
    session_id: str | None = None


class ConfigProviderRef(IncomingModel):
    id: str
    label: str
    aliases: Annotated[list[str] | MISSING, Field(title="Aliases")] = MISSING
    authenticated: bool = False


class ConfigSection(IncomingModel):
    title: str
    rows: Annotated[list[list[str]] | MISSING, Field(title="Rows")] = MISSING


class ConfigSetParams(RequestParams):
    profile: str | None = None
    key: str
    value: Any = ""
    session_id: str | None = None
    scope: str | None = None
    confirm_expensive_model: bool = False


class ConfigShowParams(RequestParams):
    profile: str | None = None


class ConfigShowResult(IncomingModel):
    sections: Annotated[list[ConfigSection] | MISSING, Field(title="Sections")] = (
        MISSING
    )


class CanonicalConfigGetResult(IncomingModel):
    value: str | None = None
    display: str | None = None
    tool_progress: str | None = None
    model: str | None = None
    provider: str | None = None
    providers: Annotated[list[ConfigProviderRef] | None, Field(title="Providers")] = (
        None
    )
    home: str | None = None
    cwd: str | None = None
    branch: str | None = None
    config: Annotated[dict[str, Any] | None, Field(title="Config")] = None
    prompt: str | None = None
    mtime: float | None = None
    mcp_rev: str | None = None
    key: str | None = None
    scope: str | None = None
    options: Annotated[
        list[Literal["normal", "fast", "auto", "cold", "ultrafast"]] | None,
        Field(title="Options"),
    ] = None


class ConfigGetResult(IncomingModel):
    value: str | None = None
    display: str | None = None
    tool_progress: str | None = None
    model: str | None = None
    provider: str | None = None
    providers: Annotated[list[ConfigProviderRef] | None, Field(title="Providers")] = (
        None
    )
    home: str | None = None
    cwd: str | None = None
    branch: str | None = None
    config: Annotated[dict[str, Any] | None, Field(title="Config")] = None
    prompt: str | None = None
    mtime: float | None = None
    mcp_rev: str | None = None


class ConfigSetResult(IncomingModel):
    key: str
    value: str | bool | None = None
    warning: str | None = None
    confirm_required: bool | None = None
    confirm_message: str | None = None
    scope: str | None = None
    deferred: bool | None = None
    tool_progress: str | None = None
    cwd: str | None = None
    branch: str | None = None
    history_reset: bool | None = None
    info: SessionLiveInfo | None = None
