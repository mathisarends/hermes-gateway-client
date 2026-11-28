# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class LlmAPI(Namespace):
    async def oneshot(
        self, params: models.LlmOneshotParams, *, timeout: float = 30
    ) -> models.LlmOneshotResult:
        return cast(
            models.LlmOneshotResult, await self._invoke("llm.oneshot", params, timeout)
        )
