# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class GatewayAPI(Namespace):
    async def capabilities(
        self, params: models.PingParams, *, timeout: float = 30
    ) -> models.GatewayCapabilitiesResult:
        return cast(
            models.GatewayCapabilitiesResult,
            await self._invoke("gateway.capabilities", params, timeout),
        )
