# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from ._missing import MISSING


class CronAction(RootModel[Literal["list", "add", "remove", "pause", "resume"]]):
    root: Annotated[
        Literal["list", "add", "remove", "pause", "resume"], Field(title="CronAction")
    ]


class CronAdmissionParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    admission_id: Annotated[str, Field(title="Admission Id")]


class CronCancelResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    ok: Annotated[bool, Field(title="Ok")]


class CronJobRow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    job_id: Annotated[str, Field(title="Job Id")]
    name: Annotated[str, Field(title="Name")] = ""
    skill: Annotated[str | None, Field(title="Skill")] = None
    skills: Annotated[list[str] | MISSING, Field(title="Skills")] = MISSING
    prompt_preview: Annotated[str, Field(title="Prompt Preview")] = ""
    model: Annotated[str | None, Field(title="Model")] = None
    provider: Annotated[str | None, Field(title="Provider")] = None
    base_url: Annotated[str | None, Field(title="Base Url")] = None
    schedule: Annotated[str, Field(title="Schedule")] = "?"
    repeat: Annotated[int | str | None, Field(title="Repeat")] = None
    deliver: Annotated[str | None, Field(title="Deliver")] = None
    next_run_at: Annotated[str | None, Field(title="Next Run At")] = None
    last_run_at: Annotated[str | None, Field(title="Last Run At")] = None
    last_status: Annotated[str | None, Field(title="Last Status")] = None
    last_delivery_error: Annotated[str | None, Field(title="Last Delivery Error")] = (
        None
    )
    last_delivery_unverified: Annotated[
        list[str] | None, Field(title="Last Delivery Unverified")
    ] = None
    last_fire_error: Annotated[str | None, Field(title="Last Fire Error")] = None
    last_error: Annotated[str | None, Field(title="Last Error")] = None
    enabled: Annotated[bool, Field(title="Enabled")] = True
    state: Annotated[str | None, Field(title="State")] = None
    paused_at: Annotated[str | None, Field(title="Paused At")] = None
    paused_reason: Annotated[str | None, Field(title="Paused Reason")] = None
    workdir: Annotated[str | None, Field(title="Workdir")] = None
    script: Annotated[str | None, Field(title="Script")] = None
    reasoning_effort: Annotated[str | None, Field(title="Reasoning Effort")] = None
    monitor_script: Annotated[str | None, Field(title="Monitor Script")] = None
    monitor_url: Annotated[str | None, Field(title="Monitor Url")] = None
    monitor_state: Annotated[Any, Field(title="Monitor State")] = None
    no_agent: Annotated[bool | None, Field(title="No Agent")] = None
    enabled_toolsets: Annotated[list[str] | None, Field(title="Enabled Toolsets")] = (
        None
    )
    continuity: Annotated[bool | None, Field(title="Continuity")] = None
    context_from: Annotated[list[str] | None, Field(title="Context From")] = None
    attach_to_session: Annotated[bool | None, Field(title="Attach To Session")] = None


class CronManageParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    action: Annotated[
        Literal["list", "add", "remove", "pause", "resume"], Field(title="CronAction")
    ] = "list"
    name: Annotated[str | None, Field(title="Name")] = None
    include_disabled: Annotated[bool | str | None, Field(title="Include Disabled")] = (
        None
    )
    schedule: Annotated[str | None, Field(title="Schedule")] = None
    prompt: Annotated[str | None, Field(title="Prompt")] = None
    repeat: Annotated[int | str | None, Field(title="Repeat")] = None
    continuity: Annotated[bool | str | None, Field(title="Continuity")] = None
    deliver: Annotated[str | None, Field(title="Deliver")] = None
    profile: Annotated[str | None, Field(title="Profile")] = None


class CronRemovedJob(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[str, Field(title="Id")]
    name: Annotated[str, Field(title="Name")] = ""
    schedule: Annotated[str | None, Field(title="Schedule")] = None


class CronRunParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    job_id: Annotated[str, Field(title="Job Id")]
    request_id: Annotated[str, Field(title="Request Id")]
    extra_prompt: Annotated[str | None, Field(title="Extra Prompt")]


class CronStatusResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    status: Annotated[str, Field(title="Status")]
    result: Annotated[list[Any] | None, Field(title="Result")]
    job_flags: Annotated[dict[str, Any] | None, Field(title="Job Flags")] = None
    job: Annotated[dict[str, Any] | None, Field(title="Job")] = None


class CronSubmitResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    session_id: Annotated[str, Field(title="Session Id")]
    admission_id: Annotated[str, Field(title="Admission Id")]


class CronManageResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    success: Annotated[bool | None, Field(title="Success")] = None
    error: Annotated[str | None, Field(title="Error")] = None
    count: Annotated[int | None, Field(title="Count")] = None
    jobs: Annotated[list[CronJobRow] | None, Field(title="Jobs")] = None
    scoped: Annotated[str | None, Field(title="Scoped")] = None
    gateway_running: Annotated[bool | None, Field(title="Gateway Running")] = None
    warning: Annotated[str | None, Field(title="Warning")] = None
    job_id: Annotated[str | None, Field(title="Job Id")] = None
    name: Annotated[str | None, Field(title="Name")] = None
    skill: Annotated[str | None, Field(title="Skill")] = None
    skills: Annotated[list[str] | None, Field(title="Skills")] = None
    schedule: Annotated[str | None, Field(title="Schedule")] = None
    repeat: Annotated[int | str | None, Field(title="Repeat")] = None
    deliver: Annotated[str | None, Field(title="Deliver")] = None
    next_run_at: Annotated[str | None, Field(title="Next Run At")] = None
    job: CronJobRow | None = None
    message: Annotated[str | None, Field(title="Message")] = None
    guidance: Annotated[Any, Field(title="Guidance")] = None
    removed_job: CronRemovedJob | None = None
