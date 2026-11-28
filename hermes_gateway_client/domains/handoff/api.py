# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import SessionParams
from hermes_gateway_client.rpc import RpcNamespace

from .models import (
    HandoffFailParams,
    HandoffFailResult,
    HandoffRequestParams,
    HandoffRequestResult,
    HandoffStateResult,
)


class HandoffApi(RpcNamespace):
    async def fail(
        self, params: HandoffFailParams, *, timeout: float = 30
    ) -> HandoffFailResult:
        """Fail a not-yet-claimed handoff (client poll timeout); CAS against the
        watcher."""
        return await self._call(
            "handoff.fail", params, HandoffFailResult, timeout=timeout
        )

    async def request(
        self, params: HandoffRequestParams, *, timeout: float = 30
    ) -> HandoffRequestResult:
        """Queue a handoff to a messaging platform's home channel; the gateway
        watcher claims it."""
        return await self._call(
            "handoff.request", params, HandoffRequestResult, timeout=timeout
        )

    async def state(
        self, params: SessionParams, *, timeout: float = 30
    ) -> HandoffStateResult:
        """Poll the handoff row for this session."""
        return await self._call(
            "handoff.state", params, HandoffStateResult, timeout=timeout
        )
