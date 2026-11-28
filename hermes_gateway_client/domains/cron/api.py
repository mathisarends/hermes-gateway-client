# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    CronAdmissionParams,
    CronCancelResult,
    CronManageParams,
    CronManageResult,
    CronRunParams,
    CronStatusResult,
    CronSubmitResult,
)


class CronCommand(StrEnum):
    CANCEL = "cron.cancel"
    MANAGE = "cron.manage"
    RECOVER = "cron.recover"
    STATUS = "cron.status"
    SUBMIT = "cron.submit"


class CronApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def cancel(
        self, *, session_id: str, admission_id: str, timeout: float = 30
    ) -> CronCancelResult:
        """Cancel a queued cron admission or latch cancellation on a started one."""
        rpc_reply = await self._executor.execute(
            method=CronCommand.CANCEL,
            params=CronAdmissionParams.from_fields(
                session_id=session_id, admission_id=admission_id
            ),
            timeout=timeout,
        )
        return decode_result(CronCancelResult, rpc_reply)

    async def manage(
        self,
        *,
        action: Literal["list", "add", "remove", "pause", "resume"] | MISSING = MISSING,
        name: str | None | MISSING = MISSING,
        include_disabled: bool | str | None | MISSING = MISSING,
        schedule: str | None | MISSING = MISSING,
        prompt: str | None | MISSING = MISSING,
        repeat: int | str | None | MISSING = MISSING,
        continuity: bool | str | None | MISSING = MISSING,
        deliver: str | None | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> CronManageResult:
        """List/add/remove/pause/resume cron jobs in the (optionally profile-
        scoped) cron store."""
        rpc_reply = await self._executor.execute(
            method=CronCommand.MANAGE,
            params=CronManageParams.from_fields(
                action=action,
                name=name,
                include_disabled=include_disabled,
                schedule=schedule,
                prompt=prompt,
                repeat=repeat,
                continuity=continuity,
                deliver=deliver,
                profile=profile,
            ),
            timeout=timeout,
        )
        return decode_result(CronManageResult, rpc_reply)

    async def recover(
        self,
        *,
        job_id: str,
        request_id: str,
        extra_prompt: str | None,
        timeout: float = 30,
    ) -> CronStatusResult:
        """Re-observe a firing after a scheduler restart (same request identity)."""
        rpc_reply = await self._executor.execute(
            method=CronCommand.RECOVER,
            params=CronRunParams.from_fields(
                job_id=job_id, request_id=request_id, extra_prompt=extra_prompt
            ),
            timeout=timeout,
        )
        return decode_result(CronStatusResult, rpc_reply)

    async def status(
        self, *, session_id: str, admission_id: str, timeout: float = 30
    ) -> CronStatusResult:
        """Status and, once terminal, the result of one cron admission."""
        rpc_reply = await self._executor.execute(
            method=CronCommand.STATUS,
            params=CronAdmissionParams.from_fields(
                session_id=session_id, admission_id=admission_id
            ),
            timeout=timeout,
        )
        return decode_result(CronStatusResult, rpc_reply)

    async def submit(
        self,
        *,
        job_id: str,
        request_id: str,
        extra_prompt: str | None,
        timeout: float = 30,
    ) -> CronSubmitResult:
        """Admit one cron firing into the owning profile's durable FIFO."""
        rpc_reply = await self._executor.execute(
            method=CronCommand.SUBMIT,
            params=CronRunParams.from_fields(
                job_id=job_id, request_id=request_id, extra_prompt=extra_prompt
            ),
            timeout=timeout,
        )
        return decode_result(CronSubmitResult, rpc_reply)
