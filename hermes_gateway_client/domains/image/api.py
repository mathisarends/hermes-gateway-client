# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Any, Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import AttachedImageResult
from hermes_gateway_client.rpc import RpcExecutor, decode_result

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


class ImageCommand(StrEnum):
    ATTACH = "image.attach"
    ATTACH_BYTES = "image.attach_bytes"
    DETACH = "image.detach"
    GENERATE = "image.generate"
    RENDER = "image.render"


class ImageApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def attach(
        self,
        *,
        session_id: str,
        path: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> AttachedImageResult:
        """Queue a gateway-visible image file for the next turn."""
        rpc_reply = await self._executor.execute(
            method=ImageCommand.ATTACH,
            params=ImageAttachParams.from_fields(
                session_id=session_id, path=path, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(AttachedImageResult, rpc_reply)

    async def attach_bytes(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        content_base64: str | None | MISSING = MISSING,
        data: str | None | MISSING = MISSING,
        filename: str | None | MISSING = MISSING,
        ext: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> AttachedImageResult | CanonicalAttachedImageResult:
        """Queue an image uploaded as base64 (remote client); reply mirrors
        image.attach."""
        rpc_reply = await self._executor.execute(
            method=ImageCommand.ATTACH_BYTES,
            params=ImageAttachBytesParams.from_fields(
                session_id=session_id,
                profile=profile,
                content_base64=content_base64,
                data=data,
                filename=filename,
                ext=ext,
            ),
            timeout=timeout,
        )
        return decode_result(
            (AttachedImageResult, CanonicalAttachedImageResult), rpc_reply
        )

    async def detach(
        self,
        *,
        session_id: str,
        path: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ImageDetachResult:
        """Drop a queued image before the turn is sent."""
        rpc_reply = await self._executor.execute(
            method=ImageCommand.DETACH,
            params=ImageDetachParams.from_fields(
                session_id=session_id, path=path, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(ImageDetachResult, rpc_reply)

    async def generate(
        self,
        *,
        prompt: str | None | MISSING = MISSING,
        aspect_ratio: str | None | MISSING = MISSING,
        probe: Any = MISSING,
        max_bytes: int | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ImageGenerateResult:
        """Generate an image through the tool's provider dispatcher and hand the
        renderer a data URL."""
        rpc_reply = await self._executor.execute(
            method=ImageCommand.GENERATE,
            params=ImageGenerateParams.from_fields(
                prompt=prompt,
                aspect_ratio=aspect_ratio,
                probe=probe,
                max_bytes=max_bytes,
            ),
            timeout=timeout,
        )
        return decode_result(ImageGenerateResult, rpc_reply)

    async def render(
        self,
        *,
        path: str,
        cols: int,
        rows: int,
        graphics: bool | MISSING = MISSING,
        terminal: Literal["kitty", "unicode"] | MISSING = MISSING,
        timeout: float = 30,
    ) -> ImageRenderResult:
        """Lay out a local image for an inline terminal preview (kitty placeholders
        or half-blocks)."""
        rpc_reply = await self._executor.execute(
            method=ImageCommand.RENDER,
            params=ImageRenderParams.from_fields(
                path=path, cols=cols, rows=rows, graphics=graphics, terminal=terminal
            ),
            timeout=timeout,
        )
        return decode_result(ImageRenderResult, rpc_reply)
