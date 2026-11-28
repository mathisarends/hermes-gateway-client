# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import TaskIdResult
from hermes_gateway_client.rpc import RpcNamespace

from .models import PreviewRestartParams


class PreviewApi(RpcNamespace):
    async def restart(
        self, params: PreviewRestartParams, *, timeout: float = 30
    ) -> TaskIdResult:
        """Spawn a hidden agent that brings the desktop preview's dev server back
        up."""
        return await self._call(
            "preview.restart", params, TaskIdResult, timeout=timeout
        )
