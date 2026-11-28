# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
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
from hermes_gateway_client.rpc import RpcNamespace


class WakeAPI(RpcNamespace):
    async def feed(
        self, params: WakeFeedParams | None = None, *, timeout: float = 30
    ) -> WakeFeedResult:
        """Push client-captured PCM into the armed detector (mic-less remote
        backends)."""
        return await self._call("wake.feed", params, WakeFeedResult, timeout=timeout)

    async def pause(
        self, params: WakeControlParams | None = None, *, timeout: float = 30
    ) -> WakePauseResult:
        """Release the mic (e.g. while the desktop's browser captures audio)."""
        return await self._call("wake.pause", params, WakePauseResult, timeout=timeout)

    async def resume(
        self, params: WakeControlParams | None = None, *, timeout: float = 30
    ) -> WakeResumeResult:
        """Reclaim the mic after a pause; no-op if the listener isn't armed."""
        return await self._call(
            "wake.resume", params, WakeResumeResult, timeout=timeout
        )

    async def start(
        self, params: WakeStartParams | None = None, *, timeout: float = 30
    ) -> WakeStartResult:
        """Arm the wake-word listener for the calling surface; refusals explain
        why."""
        return await self._call("wake.start", params, WakeStartResult, timeout=timeout)

    async def status(
        self, params: WakeStatusParams | None = None, *, timeout: float = 30
    ) -> WakeStatusResult:
        """Everything a client needs to draw the wake-word state and decide whether
        to (re)arm."""
        return await self._call(
            "wake.status", params, WakeStatusResult, timeout=timeout
        )

    async def stop(
        self, params: WakeStopParams | None = None, *, timeout: float = 30
    ) -> WakeStopResult:
        """Stop this surface's listener; persist also writes wake_word.enabled:
        false."""
        return await self._call("wake.stop", params, WakeStopResult, timeout=timeout)
