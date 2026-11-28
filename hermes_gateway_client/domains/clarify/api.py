# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import PromptResponseResult
from hermes_gateway_client.rpc import RpcNamespace

from .models import ClarifyLockParams, ClarifyLockResult, ClarifyRespondParams


class ClarifyApi(RpcNamespace):
    async def lock(
        self, params: ClarifyLockParams, *, timeout: float = 30
    ) -> ClarifyLockResult:
        """Lock one answer of a batch clarify request (editable until every
        question is locked)."""
        return await self._call(
            "clarify.lock", params, ClarifyLockResult, timeout=timeout
        )

    async def respond(
        self, params: ClarifyRespondParams, *, timeout: float = 30
    ) -> PromptResponseResult:
        """Generation-fenced answer to a pending clarify prompt (empty answer =
        skipped)."""
        return await self._call(
            "clarify.respond", params, PromptResponseResult, timeout=timeout
        )
