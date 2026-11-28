# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    CanonicalShellExecParams,
    ShellExecParams,
    ShellExecResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class ShellAPI(RpcNamespace):
    async def exec(
        self, params: ShellExecParams | CanonicalShellExecParams, *, timeout: float = 30
    ) -> ShellExecResult:
        """Run a safe (non-dangerous) shell command captured for ``!cmd`` / inline
        substitution."""
        return await self._call("shell.exec", params, ShellExecResult, timeout=timeout)
