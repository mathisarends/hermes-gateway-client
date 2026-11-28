# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel


class OnboardingEndedPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    run_id: Annotated[str, Field(title="Run Id")]
    stored_session_id: Annotated[str, Field(title="Stored Session Id")]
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


class OnboardingRunStateResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    run: Annotated[bool, Field(title="Run")]
    eligible: Annotated[bool, Field(title="Eligible")]
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    run_id: Annotated[str | None, Field(title="Run Id")] = None


class OnboardingSetRunParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    run: Annotated[bool, Field(title="Run")]
    mark_profile_offered: Annotated[bool, Field(title="Mark Profile Offered")] = False


class OnboardingSkipParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None


class OnboardingSkipResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    skipped: Annotated[bool, Field(title="Skipped")]


class OnboardingStartParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    rerun: Annotated[bool, Field(title="Rerun")] = False
    fresh_launch: Annotated[bool, Field(title="Fresh Launch")] = False
    assume_fresh: Annotated[bool, Field(title="Assume Fresh")] = False
    facts_source: Annotated[
        Literal["local", "remote"], Field(title="OnboardingFactsSource")
    ] = "local"
    locale: Annotated[str | None, Field(title="Locale")] = None


class OnboardingStartResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    stored_session_id: Annotated[str, Field(title="Stored Session Id")]
    resumed: Annotated[bool, Field(title="Resumed")]
    run_id: Annotated[str, Field(title="Run Id")]


class OnboardingStateParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    assume_fresh: Annotated[bool, Field(title="Assume Fresh")] = False
