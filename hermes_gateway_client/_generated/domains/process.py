# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    ProcessKillParams,
    ProcessKillResult,
    ProcessListParams,
    ProcessListResult,
    ProcessStopParams,
    ProcessStopResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class ProcessAPI(RpcNamespace):
    async def kill(
        self, params: ProcessKillParams, *, timeout: float = 30
    ) -> ProcessKillResult:
        """Kill one background process the caller's session owns and return its
        output snapshot."""
        return await self._call(
            "process.kill", params, ProcessKillResult, timeout=timeout
        )

    async def list(
        self, params: ProcessListParams, *, timeout: float = 30
    ) -> ProcessListResult:
        """Background processes owned by the caller's session (desktop status stack
        poll)."""
        return await self._call(
            "process.list", params, ProcessListResult, timeout=timeout
        )

    async def stop(
        self, params: ProcessStopParams | None = None, *, timeout: float = 30
    ) -> ProcessStopResult:
        """``/stop``: on the shared owner, kill the background processes
        ``session_id`` owns (required); a standalone sidecar kills every process
        it holds. Answers the count killed."""
        return await self._call(
            "process.stop", params, ProcessStopResult, timeout=timeout
        )
