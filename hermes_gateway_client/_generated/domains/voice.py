# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast

from .. import models
from ._base import Namespace


class VoiceAPI(Namespace):
    async def record(
        self, params: models.VoiceRecordParams, *, timeout: float = 30
    ) -> models.VoiceRecordResult:
        return cast(
            models.VoiceRecordResult,
            await self._invoke("voice.record", params, timeout),
        )

    async def toggle(
        self, params: models.VoiceToggleParams, *, timeout: float = 30
    ) -> models.VoiceToggleResult:
        return cast(
            models.VoiceToggleResult,
            await self._invoke("voice.toggle", params, timeout),
        )

    async def tts(
        self, params: models.VoiceTtsParams, *, timeout: float = 30
    ) -> models.VoiceTtsResult:
        return cast(
            models.VoiceTtsResult, await self._invoke("voice.tts", params, timeout)
        )
