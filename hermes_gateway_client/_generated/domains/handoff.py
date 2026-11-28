# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class HandoffAPI(Namespace):
    async def fail(
        self, params: models.HandoffFailParams, *, timeout: float = 30
    ) -> models.HandoffFailResult:
        return cast(
            models.HandoffFailResult,
            await self._invoke("handoff.fail", params, timeout),
        )

    async def request(
        self, params: models.HandoffRequestParams, *, timeout: float = 30
    ) -> models.HandoffRequestResult:
        return cast(
            models.HandoffRequestResult,
            await self._invoke("handoff.request", params, timeout),
        )

    async def state(
        self, params: models.SessionParams, *, timeout: float = 30
    ) -> models.HandoffStateResult:
        return cast(
            models.HandoffStateResult,
            await self._invoke("handoff.state", params, timeout),
        )
