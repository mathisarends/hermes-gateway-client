# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client._model import IncomingModel, RequestParams


class ClarifyLockParams(RequestParams):
    request_id: str
    question_id: str
    answer: Any = ""
    profile: str | None = None


class ClarifyLockResult(IncomingModel):
    status: Annotated[Literal["ok", "expired"], Field(title="ClarifyLockStatus")]
    remaining: Annotated[list[str] | None, Field(title="Remaining")] = None


class ClarifyQuestion(IncomingModel):
    qid: str
    question: str
    choices: Annotated[list[str] | None, Field(title="Choices")] = None
    multi_select: bool = False


class ClarifyRequestParams(IncomingModel):
    session_id: str
    questions: Annotated[list[ClarifyQuestion], Field(title="Questions")]
    answers: Annotated[dict[str, str | None] | None, Field(title="Answers")] = None


class ClarifyRespondParams(RequestParams):
    session_id: str
    execution_generation: int
    prompt_id: str
    answer: str


class ClarifyResult(BaseModel):
    model_config = ConfigDict(extra="forbid")
    answers: Annotated[dict[str, str | None] | None, Field(title="Answers")] = None
    outcome: Literal["submitted", "timed_out", "cancelled"] | None = None
