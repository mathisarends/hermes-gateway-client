# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import InputDetectDropParams, InputDetectDropResult
from hermes_gateway_client.rpc import RpcNamespace


class InputAPI(RpcNamespace):
    async def detect_drop(
        self, params: InputDetectDropParams, *, timeout: float = 30
    ) -> InputDetectDropResult:
        """Recognise a terminal file drop pasted into the composer and turn it into
        an attachment."""
        return await self._call(
            "input.detect_drop", params, InputDetectDropResult, timeout=timeout
        )
