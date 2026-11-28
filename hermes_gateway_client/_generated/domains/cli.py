# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import CliExecParams, CliExecResult
from hermes_gateway_client.rpc import RpcNamespace


class CliAPI(RpcNamespace):
    async def exec(
        self, params: CliExecParams, *, timeout: float = 30
    ) -> CliExecResult:
        """Run ``hermes <argv>`` non-interactively and capture its output;
        ``blocked`` explains a refusal."""
        return await self._call("cli.exec", params, CliExecResult, timeout=timeout)
