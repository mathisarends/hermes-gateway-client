# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from ._missing import MISSING


class FailedDelegation(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    delegation_id: Annotated[str, Field(title="Delegation Id")]
    task_index: Annotated[int, Field(title="Task Index")] = 0
    status: Annotated[str, Field(title="Status")]
    goal: Annotated[str, Field(title="Goal")] = ""
    error: Annotated[str | None, Field(title="Error")] = None
    dispatched_at: Annotated[float | None, Field(title="Dispatched At")] = None
    completed_at: Annotated[float | None, Field(title="Completed At")] = None


class SteerStatus(RootModel[Literal["queued", "rejected"]]):
    root: Annotated[Literal["queued", "rejected"], Field(title="SteerStatus")]


class SubagentIdParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    subagent_id: Annotated[str, Field(title="Subagent Id")]


class SubagentInterruptResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    found: Annotated[bool, Field(title="Found")]
    subagent_id: Annotated[str, Field(title="Subagent Id")]


class SubagentOutputTailEntry(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    tool: Annotated[str, Field(title="Tool")]
    preview: Annotated[str, Field(title="Preview")]
    is_error: Annotated[bool, Field(title="Is Error")]


class SubagentRosterEntry(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    subagents: Annotated[int, Field(title="Subagents")] = 0
    background: Annotated[int, Field(title="Background")] = 0


class SubagentRosterResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    sessions: Annotated[
        list[SubagentRosterEntry] | MISSING, Field(title="Sessions")
    ] = MISSING


class SubagentSnapshot(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    subagent_id: Annotated[str, Field(title="Subagent Id")]
    parent_id: Annotated[str | None, Field(title="Parent Id")] = None
    depth: Annotated[int | None, Field(title="Depth")] = None
    goal: Annotated[str | None, Field(title="Goal")] = None
    delegation_id: Annotated[str | None, Field(title="Delegation Id")] = None
    model: Annotated[str | None, Field(title="Model")] = None
    started_at: Annotated[float | None, Field(title="Started At")] = None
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
    tool_count: Annotated[int | None, Field(title="Tool Count")] = None
    last_tool: Annotated[str | None, Field(title="Last Tool")] = None
    accepting_steer: Annotated[bool | None, Field(title="Accepting Steer")] = None
    child_session_id: Annotated[str | None, Field(title="Child Session Id")] = None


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


class SubagentSteerParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    subagent_id: Annotated[str, Field(title="Subagent Id")]
    text: Annotated[str, Field(title="Text")]


class SubagentSteerResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    status: Annotated[Literal["queued", "rejected"], Field(title="SteerStatus")]
    subagent_id: Annotated[str, Field(title="Subagent Id")]
    text: Annotated[str, Field(title="Text")]


class SubagentTailResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    subagent_id: Annotated[str, Field(title="Subagent Id")]
    available: Annotated[bool, Field(title="Available")] = False
    text: Annotated[str, Field(title="Text")] = ""
    truncated: Annotated[bool, Field(title="Truncated")] = False


class SubagentEventPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    goal: Annotated[str, Field(title="Goal")]
    task_count: Annotated[int, Field(title="Task Count")]
    task_index: Annotated[int, Field(title="Task Index")]
    subagent_id: Annotated[str | None, Field(title="Subagent Id")] = None
    parent_id: Annotated[str | None, Field(title="Parent Id")] = None
    child_session_id: Annotated[str | None, Field(title="Child Session Id")] = None
    delegation_id: Annotated[str | None, Field(title="Delegation Id")] = None
    depth: Annotated[int | None, Field(title="Depth")] = None
    model: Annotated[str | None, Field(title="Model")] = None
    tool_count: Annotated[int | None, Field(title="Tool Count")] = None
    toolsets: Annotated[list[str] | None, Field(title="Toolsets")] = None
    input_tokens: Annotated[int | None, Field(title="Input Tokens")] = None
    output_tokens: Annotated[int | None, Field(title="Output Tokens")] = None
    reasoning_tokens: Annotated[int | None, Field(title="Reasoning Tokens")] = None
    api_calls: Annotated[int | None, Field(title="Api Calls")] = None
    files_read: Annotated[list[str] | None, Field(title="Files Read")] = None
    files_written: Annotated[list[str] | None, Field(title="Files Written")] = None
    output_tail: Annotated[
        list[SubagentOutputTailEntry] | None, Field(title="Output Tail")
    ] = None
    tool_name: Annotated[str | None, Field(title="Tool Name")] = None
    text: Annotated[str | None, Field(title="Text")] = None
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
    summary: Annotated[str | None, Field(title="Summary")] = None
    duration_seconds: Annotated[float | None, Field(title="Duration Seconds")] = None
    tool_preview: Annotated[str | None, Field(title="Tool Preview")] = None


class SubagentListResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    subagents: Annotated[list[SubagentSnapshot] | MISSING, Field(title="Subagents")] = (
        MISSING
    )
    delegations: Annotated[
        list[FailedDelegation] | MISSING, Field(title="Delegations")
    ] = MISSING
