# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from ._missing import MISSING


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
    model_config = ConfigDict(
        extra="forbid",
    )
    build: Annotated[str, Field(title="Build")]
    label: Annotated[str | None, Field(title="Label")] = None


class SetupConnectorsAnswer(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    connected: Annotated[list[str], Field(title="Connected")]
    newly_connected: Annotated[list[str] | MISSING, Field(title="Newly Connected")] = (
        MISSING
    )


class SetupConnectorsCard(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    suggested: Annotated[list[str], Field(title="Suggested")]


class SetupLayoutAnswer(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    layout: Annotated[str, Field(title="Layout")]


class SetupNameAnswer(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    name: Annotated[str, Field(title="Name")]


class SetupNameCard(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    suggested: Annotated[str | None, Field(title="Suggested")] = None


class SetupOption(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    label: Annotated[str, Field(title="Label")]


class SetupOptionsCard(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    options: Annotated[list[SetupOption], Field(title="Options")]


class SetupPluginsAnswer(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    installed: Annotated[list[str], Field(title="Installed")]
    label: Annotated[str | None, Field(title="Label")] = None


class SetupPluginsCard(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    plugins: Annotated[list[str], Field(title="Plugins")]


class SetupThemeAnswer(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    accent: Annotated[str | None, Field(title="Accent")] = None
    mode: Annotated[str | None, Field(title="Mode")] = None


class SetupThemeCard(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    picker: Annotated[str, Field(title="Picker")]


class SetupTourAnswer(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    tour: Annotated[str, Field(title="Tour")]
    label: Annotated[str | None, Field(title="Label")] = None


class SetupBeatRequestParams(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    beat: Annotated[
        Literal["name", "theme", "layout", "connectors", "plugins", "tour", "build"],
        Field(title="SetupBeat"),
    ]
    question: Annotated[str | None, Field(title="Question")] = None
    tool_call_id: Annotated[str | None, Field(title="Tool Call Id")] = None
    card: Annotated[
        SetupNameCard
        | SetupThemeCard
        | SetupOptionsCard
        | SetupConnectorsCard
        | SetupPluginsCard,
        Field(title="Card"),
    ]


class SetupBeatResult(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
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
    said: Annotated[str | None, Field(title="Said")] = None
    wrote_instead: Annotated[bool, Field(title="Wrote Instead")] = False
