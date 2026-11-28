# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel


class SetupBeat(
    RootModel[
        Literal["name", "theme", "layout", "connectors", "plugins", "tour", "build"]
    ]
):
    root: Annotated[
        Literal["name", "theme", "layout", "connectors", "plugins", "tour", "build"],
        Field(title="SetupBeat"),
    ]


class SetupBuildAnswer(BaseModel):
    model_config = ConfigDict(extra="forbid")
    build: str
    label: str | None = None


class SetupConnectorsAnswer(BaseModel):
    model_config = ConfigDict(extra="forbid")
    connected: Annotated[list[str], Field(title="Connected")]
    newly_connected: Annotated[list[str] | MISSING, Field(title="Newly Connected")] = (
        MISSING
    )


class SetupConnectorsCard(IncomingModel):
    suggested: Annotated[list[str], Field(title="Suggested")]


class SetupLayoutAnswer(BaseModel):
    model_config = ConfigDict(extra="forbid")
    layout: str


class SetupNameAnswer(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str


class SetupNameCard(IncomingModel):
    suggested: str | None = None


class SetupOption(IncomingModel):
    id: str
    label: str


class SetupOptionsCard(IncomingModel):
    options: Annotated[list[SetupOption], Field(title="Options")]


class SetupPluginsAnswer(BaseModel):
    model_config = ConfigDict(extra="forbid")
    installed: Annotated[list[str], Field(title="Installed")]
    label: str | None = None


class SetupPluginsCard(IncomingModel):
    plugins: Annotated[list[str], Field(title="Plugins")]


class SetupThemeAnswer(BaseModel):
    model_config = ConfigDict(extra="forbid")
    accent: str | None = None
    mode: str | None = None


class SetupThemeCard(IncomingModel):
    picker: str


class SetupTourAnswer(BaseModel):
    model_config = ConfigDict(extra="forbid")
    tour: str
    label: str | None = None


class SetupBeatRequestParams(IncomingModel):
    session_id: str
    beat: Annotated[
        Literal["name", "theme", "layout", "connectors", "plugins", "tour", "build"],
        Field(title="SetupBeat"),
    ]
    question: str | None = None
    tool_call_id: str | None = None
    card: Annotated[
        SetupNameCard
        | SetupThemeCard
        | SetupOptionsCard
        | SetupConnectorsCard
        | SetupPluginsCard,
        Field(title="Card"),
    ]


class SetupBeatResult(BaseModel):
    model_config = ConfigDict(extra="forbid")
    answer: Annotated[
        SetupNameAnswer
        | SetupThemeAnswer
        | SetupLayoutAnswer
        | SetupConnectorsAnswer
        | SetupPluginsAnswer
        | SetupTourAnswer
        | SetupBuildAnswer
        | None,
        Field(title="Answer"),
    ] = None
    said: str | None = None
    wrote_instead: bool = False
