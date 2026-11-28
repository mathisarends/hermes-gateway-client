# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcNamespace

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


class DisplayApi(RpcNamespace):
    async def install(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> DisplayInstallResult:
        """Run the distro package install on the gateway host; progress streams as
        display.install.log/.done."""
        return await self._call(
            "display.install", params, DisplayInstallResult, timeout=timeout
        )

    async def lease_acquire(
        self, params: DisplayLeaseAcquireParams, *, timeout: float = 30
    ) -> DisplayLeaseResult:
        """Take over: the human named by a viewer id this connection minted
        controls the screen."""
        return await self._call(
            "display.lease.acquire", params, DisplayLeaseResult, timeout=timeout
        )

    async def lease_release(
        self, params: DisplayLeaseReleaseParams | None = None, *, timeout: float = 30
    ) -> DisplayLeaseResult:
        """Hand back. Without a viewer id the release is refused while a human
        holds unless force."""
        return await self._call(
            "display.lease.release", params, DisplayLeaseResult, timeout=timeout
        )

    async def observe(
        self, params: DisplayObserveParams | None = None, *, timeout: float = 30
    ) -> DisplayObserveResult:
        """Mint a single-use ticket for /api/display/ws and the server-minted
        viewer id for this connection."""
        return await self._call(
            "display.observe", params, DisplayObserveResult, timeout=timeout
        )

    async def start(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> DisplayStatus:
        """Start this profile's Xvnc + Xfce (idempotent); blocks until the display
        is published."""
        return await self._call("display.start", params, DisplayStatus, timeout=timeout)

    async def status(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> DisplayStatus:
        """Runtime + lease snapshot for this profile's screen."""
        return await self._call(
            "display.status", params, DisplayStatus, timeout=timeout
        )

    async def stop(
        self, params: DisplayStopParams | None = None, *, timeout: float = 30
    ) -> DisplayStopResult:
        """Stop the screen. Refused (5300, code viewer_mismatch) while a human
        holds unless force."""
        return await self._call(
            "display.stop", params, DisplayStopResult, timeout=timeout
        )

    async def switchSandboxImage(
        self,
        params: DisplaySwitchSandboxImageParams | None = None,
        *,
        timeout: float = 30,
    ) -> DisplaySwitchSandboxImageResult:
        """Decide the pending default sandbox image switch for this profile;
        refused when none is pending."""
        return await self._call(
            "display.switchSandboxImage",
            params,
            DisplaySwitchSandboxImageResult,
            timeout=timeout,
        )

    async def thumbnail(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> DisplayThumbnailResult:
        """One JPEG grab of the bot's screen; read-only, never changes the lease."""
        return await self._call(
            "display.thumbnail", params, DisplayThumbnailResult, timeout=timeout
        )
