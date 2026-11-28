# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    CronAdmissionParams,
    CronCancelResult,
    CronManageParams,
    CronManageResult,
    CronRunParams,
    CronStatusResult,
    CronSubmitResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class CronAPI(RpcNamespace):
    async def cancel(
        self, params: CronAdmissionParams, *, timeout: float = 30
    ) -> CronCancelResult:
        """Cancel a queued cron admission or latch cancellation on a started one."""
        return await self._call(
            "cron.cancel", params, CronCancelResult, timeout=timeout
        )

    async def manage(
        self, params: CronManageParams | None = None, *, timeout: float = 30
    ) -> CronManageResult:
        """List/add/remove/pause/resume cron jobs in the (optionally profile-
        scoped) cron store."""
        return await self._call(
            "cron.manage", params, CronManageResult, timeout=timeout
        )

    async def recover(
        self, params: CronRunParams, *, timeout: float = 30
    ) -> CronStatusResult:
        """Re-observe a firing after a scheduler restart (same request identity)."""
        return await self._call(
            "cron.recover", params, CronStatusResult, timeout=timeout
        )

    async def status(
        self, params: CronAdmissionParams, *, timeout: float = 30
    ) -> CronStatusResult:
        """Status and, once terminal, the result of one cron admission."""
        return await self._call(
            "cron.status", params, CronStatusResult, timeout=timeout
        )

    async def submit(
        self, params: CronRunParams, *, timeout: float = 30
    ) -> CronSubmitResult:
        """Admit one cron firing into the owning profile's durable FIFO."""
        return await self._call(
            "cron.submit", params, CronSubmitResult, timeout=timeout
        )
