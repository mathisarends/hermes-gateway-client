# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import BrowserManageParams, BrowserManageResult
from hermes_gateway_client.rpc import RpcNamespace


class BrowserAPI(RpcNamespace):
    async def manage(
        self, params: BrowserManageParams | None = None, *, timeout: float = 30
    ) -> BrowserManageResult:
        """Inspect, attach to, or drop the CDP browser the tools use; ``messages``
        narrate a connect."""
        return await self._call(
            "browser.manage", params, BrowserManageResult, timeout=timeout
        )
