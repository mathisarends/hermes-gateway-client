# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    LearningDetailResult,
    LearningEditParams,
    LearningFramesParams,
    LearningFramesResult,
    LearningMutationResult,
    LearningNodeParams,
)
from hermes_gateway_client.rpc import RpcNamespace


class LearningAPI(RpcNamespace):
    async def delete(
        self, params: LearningNodeParams | None = None, *, timeout: float = 30
    ) -> LearningMutationResult:
        """Archive a skill (restorable via curator) or remove a memory chunk."""
        return await self._call(
            "learning.delete", params, LearningMutationResult, timeout=timeout
        )

    async def detail(
        self, params: LearningNodeParams | None = None, *, timeout: float = 30
    ) -> LearningDetailResult:
        """Node content (SKILL.md or memory chunk) for an edit prefill."""
        return await self._call(
            "learning.detail", params, LearningDetailResult, timeout=timeout
        )

    async def edit(
        self, params: LearningEditParams | None = None, *, timeout: float = 30
    ) -> LearningMutationResult:
        """Rewrite a node's content (SKILL.md or memory chunk)."""
        return await self._call(
            "learning.edit", params, LearningMutationResult, timeout=timeout
        )

    async def frames(
        self, params: LearningFramesParams | None = None, *, timeout: float = 30
    ) -> LearningFramesResult:
        """Pre-render the /journey timeline (frames + legend/summary) so the TUI
        walks it locally."""
        return await self._call(
            "learning.frames", params, LearningFramesResult, timeout=timeout
        )
