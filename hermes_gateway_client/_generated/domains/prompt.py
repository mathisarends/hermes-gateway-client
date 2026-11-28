# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast, overload

from .. import models
from ._base import Namespace


class PromptAPI(Namespace):
    async def background(
        self, params: models.SideAgentParams, *, timeout: float = 30
    ) -> models.TaskIdResult:
        return cast(
            models.TaskIdResult,
            await self._invoke("prompt.background", params, timeout),
        )

    async def btw(
        self, params: models.SideAgentParams, *, timeout: float = 30
    ) -> models.TaskIdResult:
        return cast(
            models.TaskIdResult, await self._invoke("prompt.btw", params, timeout)
        )

    async def cancel(
        self, params: models.PromptCancelParams, *, timeout: float = 30
    ) -> models.AdmissionStatus:
        return cast(
            models.AdmissionStatus, await self._invoke("prompt.cancel", params, timeout)
        )

    async def receipt(
        self, params: models.PromptReceiptParams, *, timeout: float = 30
    ) -> models.PromptReceiptResult:
        return cast(
            models.PromptReceiptResult,
            await self._invoke("prompt.receipt", params, timeout),
        )

    async def replace_queued(
        self, params: models.CanonicalReplaceQueuedParams, *, timeout: float = 30
    ) -> models.AdmissionStatus:
        return cast(
            models.AdmissionStatus,
            await self._invoke("prompt.replace_queued", params, timeout),
        )

    async def resolve_unknown(
        self, params: models.PromptResolveUnknownParams, *, timeout: float = 30
    ) -> models.AdmissionStatus:
        return cast(
            models.AdmissionStatus,
            await self._invoke("prompt.resolve_unknown", params, timeout),
        )

    async def steer_queued(
        self, params: models.CanonicalSteerQueuedParams, *, timeout: float = 30
    ) -> models.AdmissionStatus:
        return cast(
            models.AdmissionStatus,
            await self._invoke("prompt.steer_queued", params, timeout),
        )

    @overload
    async def submit(
        self, params: models.PromptSubmitParams, *, timeout: float = 30
    ) -> models.PromptSubmitResult: ...
    @overload
    async def submit(
        self, params: models.CanonicalSubmitParams, *, timeout: float = 30
    ) -> models.CanonicalSubmitResult: ...
    async def submit(
        self,
        params: models.PromptSubmitParams | models.CanonicalSubmitParams,
        *,
        timeout: float = 30,
    ) -> models.PromptSubmitResult | models.CanonicalSubmitResult:
        return cast(
            models.PromptSubmitResult | models.CanonicalSubmitResult,
            await self._invoke("prompt.submit", params, timeout),
        )
