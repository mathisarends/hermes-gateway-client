# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class ClientAPI(Namespace):
    async def activity(
        self, params: models.ClientActivityParams, *, timeout: float = 30
    ) -> models.EmptyResult:
        return cast(
            models.EmptyResult, await self._invoke("client.activity", params, timeout)
        )

    async def capabilities(
        self, params: models.ClientCapabilitiesParams, *, timeout: float = 30
    ) -> models.ClientCapabilitiesResult:
        return cast(
            models.ClientCapabilitiesResult,
            await self._invoke("client.capabilities", params, timeout),
        )
