# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._model import IncomingModel


class TourPreset(RootModel[Literal["quick", "full"]]):
    root: Annotated[
        Literal["quick", "full"],
        Field(
            description="Which built-in tour ``start`` without steps runs.",
            title="TourPreset",
        ),
    ]


class TourStep(IncomingModel):
    selector: str | None = None
    title: str | None = None
    text: str | None = None
    side: str | None = None


class TourRequestParams(IncomingModel):
    session_id: str
    action: str
    surface: str | None = None
    selector: str | None = None
    title: str | None = None
    text: str | None = None
    side: str | None = None
    steps: Annotated[list[TourStep] | None, Field(title="Steps")] = None
    step_index: int | None = None
    preset: Literal["quick", "full"] | None = None
