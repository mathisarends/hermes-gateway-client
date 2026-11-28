# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import RequestAnswerParams, RequestAnswerResult
from hermes_gateway_client.rpc import RpcNamespace


class RequestAPI(RpcNamespace):
    async def answer(
        self, params: RequestAnswerParams, *, timeout: float = 30
    ) -> RequestAnswerResult:
        """Answer an open server→client request from a client that never received
        the frame."""
        return await self._call(
            "request.answer", params, RequestAnswerResult, timeout=timeout
        )
