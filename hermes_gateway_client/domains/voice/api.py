# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    VoiceRecordParams,
    VoiceRecordResult,
    VoiceToggleParams,
    VoiceToggleResult,
    VoiceTtsParams,
    VoiceTtsResult,
)


class VoiceCommand(StrEnum):
    RECORD = "voice.record"
    TOGGLE = "voice.toggle"
    TTS = "voice.tts"


class VoiceApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def record(
        self,
        *,
        action: Literal["start", "stop"] | MISSING = MISSING,
        session_id: str | None | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> VoiceRecordResult:
        """VAD-bounded push-to-talk; the transcript arrives as a voice.transcript
        event."""
        rpc_reply = await self._executor.execute(
            method=VoiceCommand.RECORD,
            params=VoiceRecordParams.from_fields(
                action=action, session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(VoiceRecordResult, rpc_reply)

    async def toggle(
        self,
        *,
        action: Literal["status", "on", "off", "tts"] | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> VoiceToggleResult:
        """/voice parity: report, flip voice mode on/off, or toggle speech output."""
        rpc_reply = await self._executor.execute(
            method=VoiceCommand.TOGGLE,
            params=VoiceToggleParams.from_fields(action=action, profile=profile),
            timeout=timeout,
        )
        return decode_result(VoiceToggleResult, rpc_reply)

    async def tts(
        self, *, text: str, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> VoiceTtsResult:
        """Speak text through the backend TTS engine (barge-in aware)."""
        rpc_reply = await self._executor.execute(
            method=VoiceCommand.TTS,
            params=VoiceTtsParams.from_fields(text=text, profile=profile),
            timeout=timeout,
        )
        return decode_result(VoiceTtsResult, rpc_reply)
