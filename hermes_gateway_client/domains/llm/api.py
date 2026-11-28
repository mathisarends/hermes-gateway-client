# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.rpc import RpcNamespace

from .models import LlmOneshotParams, LlmOneshotResult


class LlmApi(RpcNamespace):
    async def oneshot(
        self, params: LlmOneshotParams | None = None, *, timeout: float = 30
    ) -> LlmOneshotResult:
        """Stateless one-shot LLM completion (titles, ideas) on the session's or
        the task backend."""
        return await self._call(
            "llm.oneshot", params, LlmOneshotResult, timeout=timeout
        )
