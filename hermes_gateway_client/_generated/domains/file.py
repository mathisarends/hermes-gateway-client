# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import FileAttachParams, FileAttachResult
from hermes_gateway_client.rpc import RpcNamespace


class FileAPI(RpcNamespace):
    async def attach(
        self, params: FileAttachParams, *, timeout: float = 30
    ) -> FileAttachResult:
        """Stage a non-image file into the session workspace and hand back its
        @file: ref."""
        return await self._call(
            "file.attach", params, FileAttachResult, timeout=timeout
        )
