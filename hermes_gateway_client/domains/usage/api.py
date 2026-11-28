# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import ProfileParams, UsageModel
from hermes_gateway_client.rpc import RpcNamespace


class UsageApi(RpcNamespace):
    async def bars(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> UsageModel:
        """Two-bar dollar usage view shared by /usage, /topup and /subscription;
        fail-open to unavailable."""
        return await self._call("usage.bars", params, UsageModel, timeout=timeout)
