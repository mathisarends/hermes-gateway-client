# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class CronAPI(Namespace):
    async def cancel(
        self, params: models.CronAdmissionParams, *, timeout: float = 30
    ) -> models.CronCancelResult:
        return cast(
            models.CronCancelResult, await self._invoke("cron.cancel", params, timeout)
        )

    async def manage(
        self, params: models.CronManageParams, *, timeout: float = 30
    ) -> models.CronManageResult:
        return cast(
            models.CronManageResult, await self._invoke("cron.manage", params, timeout)
        )

    async def recover(
        self, params: models.CronRunParams, *, timeout: float = 30
    ) -> models.CronStatusResult:
        return cast(
            models.CronStatusResult, await self._invoke("cron.recover", params, timeout)
        )

    async def status(
        self, params: models.CronAdmissionParams, *, timeout: float = 30
    ) -> models.CronStatusResult:
        return cast(
            models.CronStatusResult, await self._invoke("cron.status", params, timeout)
        )

    async def submit(
        self, params: models.CronRunParams, *, timeout: float = 30
    ) -> models.CronSubmitResult:
        return cast(
            models.CronSubmitResult, await self._invoke("cron.submit", params, timeout)
        )
