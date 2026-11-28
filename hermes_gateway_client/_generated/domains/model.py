# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    ModelDisconnectParams,
    ModelDisconnectResult,
    ModelOptionsParams,
    ModelOptionsResult,
    ModelSaveKeyParams,
    ModelSaveKeyResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class ModelAPI(RpcNamespace):
    async def disconnect(
        self, params: ModelDisconnectParams, *, timeout: float = 30
    ) -> ModelDisconnectResult:
        """Remove every credential (env keys and OAuth state) for a provider."""
        return await self._call(
            "model.disconnect", params, ModelDisconnectResult, timeout=timeout
        )

    async def options(
        self, params: ModelOptionsParams | None = None, *, timeout: float = 30
    ) -> ModelOptionsResult:
        """Provider/model inventory for the picker, layered over the session's live
        provider when given."""
        return await self._call(
            "model.options", params, ModelOptionsResult, timeout=timeout
        )

    async def save_key(
        self, params: ModelSaveKeyParams, *, timeout: float = 30
    ) -> ModelSaveKeyResult:
        """Save an API key for a provider and return its refreshed inventory row."""
        return await self._call(
            "model.save_key", params, ModelSaveKeyResult, timeout=timeout
        )
