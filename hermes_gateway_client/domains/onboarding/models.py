# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._model import IncomingModel, RequestParams


class OnboardingEndedPayload(IncomingModel):
    run_id: str
    stored_session_id: str
    outcome: Annotated[
        Literal["done", "skipped", "replaced", "deleted"],
        Field(title="OnboardingOutcome"),
    ]


class OnboardingFactsSource(RootModel[Literal["local", "remote"]]):
    root: Annotated[Literal["local", "remote"], Field(title="OnboardingFactsSource")]


class OnboardingOutcome(RootModel[Literal["done", "skipped", "replaced", "deleted"]]):
    root: Annotated[
        Literal["done", "skipped", "replaced", "deleted"],
        Field(title="OnboardingOutcome"),
    ]


class OnboardingRunStateResult(IncomingModel):
    run: bool
    eligible: bool
    session_id: str | None = None
    run_id: str | None = None


class OnboardingSetRunParams(RequestParams):
    run: bool
    mark_profile_offered: bool = False


class OnboardingSkipParams(RequestParams):
    session_id: str
    profile: str | None = None


class OnboardingSkipResult(IncomingModel):
    skipped: bool


class OnboardingStartParams(RequestParams):
    rerun: bool = False
    fresh_launch: bool = False
    assume_fresh: bool = False
    facts_source: Annotated[
        Literal["local", "remote"], Field(title="OnboardingFactsSource")
    ] = "local"
    locale: str | None = None


class OnboardingStartResult(IncomingModel):
    session_id: str
    stored_session_id: str
    resumed: bool
    run_id: str


class OnboardingStateParams(RequestParams):
    assume_fresh: bool = False
