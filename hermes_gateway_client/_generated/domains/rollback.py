# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    RollbackDiffParams,
    RollbackDiffResult,
    RollbackListParams,
    RollbackListResult,
    RollbackRestoreParams,
    RollbackRestoreResult,
    RollbackSessionDiffParams,
    RollbackSessionDiffResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class RollbackAPI(RpcNamespace):
    async def diff(
        self, params: RollbackDiffParams, *, timeout: float = 30
    ) -> RollbackDiffResult:
        """Diff between a checkpoint and the working tree, with an ANSI rendering
        sized to the TUI."""
        return await self._call(
            "rollback.diff", params, RollbackDiffResult, timeout=timeout
        )

    async def list(
        self, params: RollbackListParams, *, timeout: float = 30
    ) -> RollbackListResult:
        """Checkpoints for the session's cwd; ``enabled: false`` when checkpointing
        is off."""
        return await self._call(
            "rollback.list", params, RollbackListResult, timeout=timeout
        )

    async def restore(
        self, params: RollbackRestoreParams, *, timeout: float = 30
    ) -> RollbackRestoreResult:
        """Restore the working tree (or one file) to a checkpoint by hash or
        1-based index."""
        return await self._call(
            "rollback.restore", params, RollbackRestoreResult, timeout=timeout
        )

    async def session_diff(
        self, params: RollbackSessionDiffParams, *, timeout: float = 30
    ) -> RollbackSessionDiffResult:
        """The classic CLI's /diff session: everything changed since the session's
        earliest retained checkpoint, as data for its terminal renderer."""
        return await self._call(
            "rollback.session_diff", params, RollbackSessionDiffResult, timeout=timeout
        )
