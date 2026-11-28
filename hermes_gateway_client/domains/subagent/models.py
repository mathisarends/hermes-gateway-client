# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams


class FailedDelegation(IncomingModel):
    delegation_id: str
    task_index: int = 0
    status: str
    goal: str = ""
    error: str | None = None
    dispatched_at: float | None = None
    completed_at: float | None = None


class SteerStatus(RootModel[Literal["queued", "rejected"]]):
    root: Annotated[Literal["queued", "rejected"], Field(title="SteerStatus")]


class SubagentIdParams(RequestParams):
    session_id: str
    profile: str | None = None
    subagent_id: str


class SubagentInterruptResult(IncomingModel):
    found: bool
    subagent_id: str


class SubagentOutputTailEntry(IncomingModel):
    tool: str
    preview: str
    is_error: bool


class SubagentRosterEntry(IncomingModel):
    session_id: str
    subagents: int = 0
    background: int = 0


class SubagentRosterResult(IncomingModel):
    sessions: Annotated[
        list[SubagentRosterEntry] | MISSING, Field(title="Sessions")
    ] = MISSING


class SubagentSnapshot(IncomingModel):
    subagent_id: str
    parent_id: str | None = None
    depth: int | None = None
    goal: str | None = None
    delegation_id: str | None = None
    model: str | None = None
    started_at: float | None = None
    status: (
        Literal[
            "queued",
            "running",
            "completed",
            "failed",
            "error",
            "timeout",
            "interrupted",
        ]
        | None
    ) = None
    tool_count: int | None = None
    last_tool: str | None = None
    accepting_steer: bool | None = None
    child_session_id: str | None = None


class SubagentStatus(
    RootModel[
        Literal[
            "queued",
            "running",
            "completed",
            "failed",
            "error",
            "timeout",
            "interrupted",
        ]
    ]
):
    root: Annotated[
        Literal[
            "queued",
            "running",
            "completed",
            "failed",
            "error",
            "timeout",
            "interrupted",
        ],
        Field(
            description="Lifecycle of one delegated child (``tools/delegate_tool_child_run.py``); ``failed`` /\n``error`` / ``timeout`` / ``interrupted`` / ``completed`` are terminal.",
            title="SubagentStatus",
        ),
    ]


class SubagentSteerParams(RequestParams):
    session_id: str
    profile: str | None = None
    subagent_id: str
    text: str


class SubagentSteerResult(IncomingModel):
    status: Annotated[Literal["queued", "rejected"], Field(title="SteerStatus")]
    subagent_id: str
    text: str


class SubagentTailResult(IncomingModel):
    subagent_id: str
    available: bool = False
    text: str = ""
    truncated: bool = False


class SubagentEventPayload(IncomingModel):
    goal: str
    task_count: int
    task_index: int
    subagent_id: str | None = None
    parent_id: str | None = None
    child_session_id: str | None = None
    delegation_id: str | None = None
    depth: int | None = None
    model: str | None = None
    tool_count: int | None = None
    toolsets: Annotated[list[str] | None, Field(title="Toolsets")] = None
    input_tokens: int | None = None
    output_tokens: int | None = None
    reasoning_tokens: int | None = None
    api_calls: int | None = None
    files_read: Annotated[list[str] | None, Field(title="Files Read")] = None
    files_written: Annotated[list[str] | None, Field(title="Files Written")] = None
    output_tail: Annotated[
        list[SubagentOutputTailEntry] | None, Field(title="Output Tail")
    ] = None
    tool_name: str | None = None
    text: str | None = None
    status: (
        Literal[
            "queued",
            "running",
            "completed",
            "failed",
            "error",
            "timeout",
            "interrupted",
        ]
        | None
    ) = None
    summary: str | None = None
    duration_seconds: float | None = None
    tool_preview: str | None = None


class SubagentListResult(IncomingModel):
    subagents: Annotated[list[SubagentSnapshot] | MISSING, Field(title="Subagents")] = (
        MISSING
    )
    delegations: Annotated[
        list[FailedDelegation] | MISSING, Field(title="Delegations")
    ] = MISSING
