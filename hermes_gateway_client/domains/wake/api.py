# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    WakeControlParams,
    WakeFeedParams,
    WakeFeedResult,
    WakePauseResult,
    WakeResumeResult,
    WakeStartParams,
    WakeStartResult,
    WakeStatusParams,
    WakeStatusResult,
    WakeStopParams,
    WakeStopResult,
)


class WakeCommand(StrEnum):
    FEED = "wake.feed"
    PAUSE = "wake.pause"
    RESUME = "wake.resume"
    START = "wake.start"
    STATUS = "wake.status"
    STOP = "wake.stop"


class WakeApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def feed(
        self,
        *,
        pcm: str | None | MISSING = MISSING,
        pcm_b64: str | None | MISSING = MISSING,
        sample_rate: int | None | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> WakeFeedResult:
        """Push client-captured PCM into the armed detector (mic-less remote
        backends)."""
        rpc_reply = await self._executor.execute(
            method=WakeCommand.FEED,
            params=WakeFeedParams.from_fields(
                pcm=pcm, pcm_b64=pcm_b64, sample_rate=sample_rate, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(WakeFeedResult, rpc_reply)

    async def pause(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> WakePauseResult:
        """Release the mic (e.g. while the desktop's browser captures audio)."""
        rpc_reply = await self._executor.execute(
            method=WakeCommand.PAUSE,
            params=WakeControlParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(WakePauseResult, rpc_reply)

    async def resume(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> WakeResumeResult:
        """Reclaim the mic after a pause; no-op if the listener isn't armed."""
        rpc_reply = await self._executor.execute(
            method=WakeCommand.RESUME,
            params=WakeControlParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(WakeResumeResult, rpc_reply)

    async def start(
        self,
        *,
        surface: str | None | MISSING = MISSING,
        persist: bool | None | MISSING = MISSING,
        client_capture: bool | None | MISSING = MISSING,
        session_id: str | None | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> WakeStartResult:
        """Arm the wake-word listener for the calling surface; refusals explain
        why."""
        rpc_reply = await self._executor.execute(
            method=WakeCommand.START,
            params=WakeStartParams.from_fields(
                surface=surface,
                persist=persist,
                client_capture=client_capture,
                session_id=session_id,
                profile=profile,
            ),
            timeout=timeout,
        )
        return decode_result(WakeStartResult, rpc_reply)

    async def status(
        self,
        *,
        surface: str | None | MISSING = MISSING,
        client_capture: bool | None | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> WakeStatusResult:
        """Everything a client needs to draw the wake-word state and decide whether
        to (re)arm."""
        rpc_reply = await self._executor.execute(
            method=WakeCommand.STATUS,
            params=WakeStatusParams.from_fields(
                surface=surface, client_capture=client_capture, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(WakeStatusResult, rpc_reply)

    async def stop(
        self,
        *,
        persist: bool | None | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> WakeStopResult:
        """Stop this surface's listener; persist also writes wake_word.enabled:
        false."""
        rpc_reply = await self._executor.execute(
            method=WakeCommand.STOP,
            params=WakeStopParams.from_fields(persist=persist, profile=profile),
            timeout=timeout,
        )
        return decode_result(WakeStopResult, rpc_reply)
