# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    VoiceRecordParams,
    VoiceRecordResult,
    VoiceToggleParams,
    VoiceToggleResult,
    VoiceTtsParams,
    VoiceTtsResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class VoiceAPI(RpcNamespace):
    async def record(
        self, params: VoiceRecordParams | None = None, *, timeout: float = 30
    ) -> VoiceRecordResult:
        """VAD-bounded push-to-talk; the transcript arrives as a voice.transcript
        event."""
        return await self._call(
            "voice.record", params, VoiceRecordResult, timeout=timeout
        )

    async def toggle(
        self, params: VoiceToggleParams | None = None, *, timeout: float = 30
    ) -> VoiceToggleResult:
        """/voice parity: report, flip voice mode on/off, or toggle speech output."""
        return await self._call(
            "voice.toggle", params, VoiceToggleResult, timeout=timeout
        )

    async def tts(
        self, params: VoiceTtsParams, *, timeout: float = 30
    ) -> VoiceTtsResult:
        """Speak text through the backend TTS engine (barge-in aware)."""
        return await self._call("voice.tts", params, VoiceTtsResult, timeout=timeout)
