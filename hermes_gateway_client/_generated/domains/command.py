# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class CommandAPI(Namespace):
    async def dispatch(
        self, params: models.CommandDispatchParams, *, timeout: float = 30
    ) -> models.CommandDispatchResult:
        return cast(
            models.CommandDispatchResult,
            await self._invoke("command.dispatch", params, timeout),
        )

    async def observe(
        self, params: models.CommandObserveParams, *, timeout: float = 30
    ) -> models.CommandObserveResult:
        return cast(
            models.CommandObserveResult,
            await self._invoke("command.observe", params, timeout),
        )

    async def resolve(
        self, params: models.CommandResolveParams, *, timeout: float = 30
    ) -> models.CommandResolveResult:
        return cast(
            models.CommandResolveResult,
            await self._invoke("command.resolve", params, timeout),
        )
