# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Any, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client._model import IncomingModel, RequestParams


class CronAction(RootModel[Literal["list", "add", "remove", "pause", "resume"]]):
    root: Annotated[
        Literal["list", "add", "remove", "pause", "resume"], Field(title="CronAction")
    ]


class CronAdmissionParams(RequestParams):
    session_id: str
    admission_id: str


class CronCancelResult(IncomingModel):
    ok: bool


class CronJobRow(IncomingModel):
    job_id: str
    name: str = ""
    skill: str | None = None
    skills: Annotated[list[str] | MISSING, Field(title="Skills")] = MISSING
    prompt_preview: str = ""
    model: str | None = None
    provider: str | None = None
    base_url: str | None = None
    schedule: str = "?"
    repeat: int | str | None = None
    deliver: str | None = None
    next_run_at: str | None = None
    last_run_at: str | None = None
    last_status: str | None = None
    last_delivery_error: str | None = None
    last_delivery_unverified: Annotated[
        list[str] | None, Field(title="Last Delivery Unverified")
    ] = None
    last_fire_error: str | None = None
    last_error: str | None = None
    enabled: bool = True
    state: str | None = None
    paused_at: str | None = None
    paused_reason: str | None = None
    workdir: str | None = None
    script: str | None = None
    reasoning_effort: str | None = None
    monitor_script: str | None = None
    monitor_url: str | None = None
    monitor_state: Any = None
    no_agent: bool | None = None
    enabled_toolsets: Annotated[list[str] | None, Field(title="Enabled Toolsets")] = (
        None
    )
    continuity: bool | None = None
    context_from: Annotated[list[str] | None, Field(title="Context From")] = None
    attach_to_session: bool | None = None


class CronManageParams(RequestParams):
    action: Annotated[
        Literal["list", "add", "remove", "pause", "resume"], Field(title="CronAction")
    ] = "list"
    name: str | None = None
    include_disabled: bool | str | None = None
    schedule: str | None = None
    prompt: str | None = None
    repeat: int | str | None = None
    continuity: bool | str | None = None
    deliver: str | None = None
    profile: str | None = None


class CronRemovedJob(IncomingModel):
    id: str
    name: str = ""
    schedule: str | None = None


class CronRunParams(RequestParams):
    job_id: str
    request_id: str
    extra_prompt: str | None


class CronStatusResult(IncomingModel):
    status: str
    result: Annotated[list[Any] | None, Field(title="Result")]
    job_flags: Annotated[dict[str, Any] | None, Field(title="Job Flags")] = None
    job: Annotated[dict[str, Any] | None, Field(title="Job")] = None


class CronSubmitResult(IncomingModel):
    session_id: str
    admission_id: str


class CronManageResult(IncomingModel):
    success: bool | None = None
    error: str | None = None
    count: int | None = None
    jobs: Annotated[list[CronJobRow] | None, Field(title="Jobs")] = None
    scoped: str | None = None
    gateway_running: bool | None = None
    warning: str | None = None
    job_id: str | None = None
    name: str | None = None
    skill: str | None = None
    skills: Annotated[list[str] | None, Field(title="Skills")] = None
    schedule: str | None = None
    repeat: int | str | None = None
    deliver: str | None = None
    next_run_at: str | None = None
    job: CronJobRow | None = None
    message: str | None = None
    guidance: Any = None
    removed_job: CronRemovedJob | None = None
