# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import AttachedImageResult
from hermes_gateway_client.rpc import RpcNamespace

from .models import (
    CanonicalAttachedImageResult,
    ImageAttachBytesParams,
    ImageAttachParams,
    ImageDetachParams,
    ImageDetachResult,
    ImageGenerateParams,
    ImageGenerateResult,
    ImageRenderParams,
    ImageRenderResult,
)


class ImageApi(RpcNamespace):
    async def attach(
        self, params: ImageAttachParams, *, timeout: float = 30
    ) -> AttachedImageResult:
        """Queue a gateway-visible image file for the next turn."""
        return await self._call(
            "image.attach", params, AttachedImageResult, timeout=timeout
        )

    async def attach_bytes(
        self, params: ImageAttachBytesParams, *, timeout: float = 30
    ) -> AttachedImageResult | CanonicalAttachedImageResult:
        """Queue an image uploaded as base64 (remote client); reply mirrors
        image.attach."""
        return await self._call(
            "image.attach_bytes",
            params,
            (AttachedImageResult, CanonicalAttachedImageResult),
            timeout=timeout,
        )

    async def detach(
        self, params: ImageDetachParams, *, timeout: float = 30
    ) -> ImageDetachResult:
        """Drop a queued image before the turn is sent."""
        return await self._call(
            "image.detach", params, ImageDetachResult, timeout=timeout
        )

    async def generate(
        self, params: ImageGenerateParams | None = None, *, timeout: float = 30
    ) -> ImageGenerateResult:
        """Generate an image through the tool's provider dispatcher and hand the
        renderer a data URL."""
        return await self._call(
            "image.generate", params, ImageGenerateResult, timeout=timeout
        )

    async def render(
        self, params: ImageRenderParams, *, timeout: float = 30
    ) -> ImageRenderResult:
        """Lay out a local image for an inline terminal preview (kitty placeholders
        or half-blocks)."""
        return await self._call(
            "image.render", params, ImageRenderResult, timeout=timeout
        )
