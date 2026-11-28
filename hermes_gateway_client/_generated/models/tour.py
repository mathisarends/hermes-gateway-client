# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel


class TourPreset(RootModel[Literal["quick", "full"]]):
    root: Annotated[
        Literal["quick", "full"],
        Field(
            description="Which built-in tour ``start`` without steps runs.",
            title="TourPreset",
        ),
    ]


class TourStep(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    selector: Annotated[str | None, Field(title="Selector")] = None
    title: Annotated[str | None, Field(title="Title")] = None
    text: Annotated[str | None, Field(title="Text")] = None
    side: Annotated[str | None, Field(title="Side")] = None


class TourRequestParams(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    action: Annotated[str, Field(title="Action")]
    surface: Annotated[str | None, Field(title="Surface")] = None
    selector: Annotated[str | None, Field(title="Selector")] = None
    title: Annotated[str | None, Field(title="Title")] = None
    text: Annotated[str | None, Field(title="Text")] = None
    side: Annotated[str | None, Field(title="Side")] = None
    steps: Annotated[list[TourStep] | None, Field(title="Steps")] = None
    step_index: Annotated[int | None, Field(title="Step Index")] = None
    preset: Literal["quick", "full"] | None = None
