# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.models import ProfileParams
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    DisplayInstallResult,
    DisplayLeaseAcquireParams,
    DisplayLeaseReleaseParams,
    DisplayLeaseResult,
    DisplayObserveParams,
    DisplayObserveResult,
    DisplayStatus,
    DisplayStopParams,
    DisplayStopResult,
    DisplaySwitchSandboxImageParams,
    DisplaySwitchSandboxImageResult,
    DisplayThumbnailResult,
)


class DisplayCommand(StrEnum):
    INSTALL = "display.install"
    LEASE_ACQUIRE = "display.lease.acquire"
    LEASE_RELEASE = "display.lease.release"
    OBSERVE = "display.observe"
    START = "display.start"
    STATUS = "display.status"
    STOP = "display.stop"
    SWITCHSANDBOXIMAGE = "display.switchSandboxImage"
    THUMBNAIL = "display.thumbnail"


class DisplayApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def install(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> DisplayInstallResult:
        """Run the distro package install on the gateway host; progress streams as
        display.install.log/.done."""
        params = ProfileParams.from_fields(profile=profile)
        rpc_reply = await self._executor.execute(
            method=DisplayCommand.INSTALL, params=params, timeout=timeout
        )
        return decode_result(DisplayInstallResult, rpc_reply)

    async def lease_acquire(
        self,
        *,
        viewer_id: str,
        profile: str | None | MISSING = MISSING,
        reason: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> DisplayLeaseResult:
        """Take over: the human named by a viewer id this connection minted
        controls the screen."""
        params = DisplayLeaseAcquireParams.from_fields(
            viewer_id=viewer_id, profile=profile, reason=reason
        )
        rpc_reply = await self._executor.execute(
            method=DisplayCommand.LEASE_ACQUIRE, params=params, timeout=timeout
        )
        return decode_result(DisplayLeaseResult, rpc_reply)

    async def lease_release(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        viewer_id: str | None | MISSING = MISSING,
        force: bool | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> DisplayLeaseResult:
        """Hand back. Without a viewer id the release is refused while a human
        holds unless force."""
        params = DisplayLeaseReleaseParams.from_fields(
            profile=profile, viewer_id=viewer_id, force=force
        )
        rpc_reply = await self._executor.execute(
            method=DisplayCommand.LEASE_RELEASE, params=params, timeout=timeout
        )
        return decode_result(DisplayLeaseResult, rpc_reply)

    async def observe(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        viewer_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> DisplayObserveResult:
        """Mint a single-use ticket for /api/display/ws and the server-minted
        viewer id for this connection."""
        params = DisplayObserveParams.from_fields(profile=profile, viewer_id=viewer_id)
        rpc_reply = await self._executor.execute(
            method=DisplayCommand.OBSERVE, params=params, timeout=timeout
        )
        return decode_result(DisplayObserveResult, rpc_reply)

    async def start(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> DisplayStatus:
        """Start this profile's Xvnc + Xfce (idempotent); blocks until the display
        is published."""
        params = ProfileParams.from_fields(profile=profile)
        rpc_reply = await self._executor.execute(
            method=DisplayCommand.START, params=params, timeout=timeout
        )
        return decode_result(DisplayStatus, rpc_reply)

    async def status(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> DisplayStatus:
        """Runtime + lease snapshot for this profile's screen."""
        params = ProfileParams.from_fields(profile=profile)
        rpc_reply = await self._executor.execute(
            method=DisplayCommand.STATUS, params=params, timeout=timeout
        )
        return decode_result(DisplayStatus, rpc_reply)

    async def stop(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        force: bool | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> DisplayStopResult:
        """Stop the screen. Refused (5300, code viewer_mismatch) while a human
        holds unless force."""
        params = DisplayStopParams.from_fields(profile=profile, force=force)
        rpc_reply = await self._executor.execute(
            method=DisplayCommand.STOP, params=params, timeout=timeout
        )
        return decode_result(DisplayStopResult, rpc_reply)

    async def switchSandboxImage(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        approve: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> DisplaySwitchSandboxImageResult:
        """Decide the pending default sandbox image switch for this profile;
        refused when none is pending."""
        params = DisplaySwitchSandboxImageParams.from_fields(
            profile=profile, approve=approve
        )
        rpc_reply = await self._executor.execute(
            method=DisplayCommand.SWITCHSANDBOXIMAGE, params=params, timeout=timeout
        )
        return decode_result(DisplaySwitchSandboxImageResult, rpc_reply)

    async def thumbnail(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> DisplayThumbnailResult:
        """One JPEG grab of the bot's screen; read-only, never changes the lease."""
        params = ProfileParams.from_fields(profile=profile)
        rpc_reply = await self._executor.execute(
            method=DisplayCommand.THUMBNAIL, params=params, timeout=timeout
        )
        return decode_result(DisplayThumbnailResult, rpc_reply)
