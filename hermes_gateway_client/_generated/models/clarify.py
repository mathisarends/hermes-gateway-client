# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field


class ClarifyLockParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    request_id: Annotated[str, Field(title="Request Id")]
    question_id: Annotated[str, Field(title="Question Id")]
    answer: Annotated[Any, Field(title="Answer")] = ""
    profile: Annotated[str | None, Field(title="Profile")] = None


class ClarifyLockResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    status: Annotated[Literal["ok", "expired"], Field(title="ClarifyLockStatus")]
    remaining: Annotated[list[str] | None, Field(title="Remaining")] = None


class ClarifyQuestion(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    qid: Annotated[str, Field(title="Qid")]
    question: Annotated[str, Field(title="Question")]
    choices: Annotated[list[str] | None, Field(title="Choices")] = None
    multi_select: Annotated[bool, Field(title="Multi Select")] = False


class ClarifyRequestParams(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    questions: Annotated[list[ClarifyQuestion], Field(title="Questions")]
    answers: Annotated[dict[str, str | None] | None, Field(title="Answers")] = None


class ClarifyRespondParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    execution_generation: Annotated[int, Field(title="Execution Generation")]
    prompt_id: Annotated[str, Field(title="Prompt Id")]
    answer: Annotated[str, Field(title="Answer")]


class ClarifyResult(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    answers: Annotated[dict[str, str | None] | None, Field(title="Answers")] = None
    outcome: Annotated[
        Literal["submitted", "timed_out", "cancelled"] | None, Field(title="Outcome")
    ] = None
