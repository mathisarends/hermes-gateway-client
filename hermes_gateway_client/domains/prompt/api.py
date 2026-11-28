# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from typing import overload

from hermes_gateway_client.domains.shared.models import AdmissionStatus, TaskIdResult
from hermes_gateway_client.rpc import RpcNamespace

from .models import (
    CanonicalReplaceQueuedParams,
    CanonicalSteerQueuedParams,
    CanonicalSubmitParams,
    CanonicalSubmitResult,
    PromptCancelParams,
    PromptReceiptParams,
    PromptReceiptResult,
    PromptResolveUnknownParams,
    PromptSubmitParams,
    PromptSubmitResult,
    SideAgentParams,
)


class PromptApi(RpcNamespace):
    async def background(
        self, params: SideAgentParams, *, timeout: float = 30
    ) -> TaskIdResult:
        """Run a task on a fresh agent in the background; the answer arrives as
        background.complete."""
        return await self._call(
            "prompt.background", params, TaskIdResult, timeout=timeout
        )

    async def btw(
        self, params: SideAgentParams, *, timeout: float = 30
    ) -> TaskIdResult:
        """Side question over a snapshot of the live conversation; the answer
        arrives as btw.complete."""
        return await self._call("prompt.btw", params, TaskIdResult, timeout=timeout)

    async def cancel(
        self, params: PromptCancelParams, *, timeout: float = 30
    ) -> AdmissionStatus:
        """Retire a queued admission; a started one is interrupted in the same
        call."""
        return await self._call(
            "prompt.cancel", params, AdmissionStatus, timeout=timeout
        )

    async def receipt(
        self, params: PromptReceiptParams, *, timeout: float = 30
    ) -> PromptReceiptResult:
        """Current receipt of one admission the caller submitted (or controls)."""
        return await self._call(
            "prompt.receipt", params, PromptReceiptResult, timeout=timeout
        )

    async def replace_queued(
        self, params: CanonicalReplaceQueuedParams, *, timeout: float = 30
    ) -> AdmissionStatus:
        """Cancel a still-queued admission and admit the edited prompt as a new
        admission at the back of the FIFO, in one write bound to the replaced
        admission. Refusals: admission_started, admission_conflict (the
        submission_id replaced another admission), queue_full,
        unsupported_control, not_found."""
        return await self._call(
            "prompt.replace_queued", params, AdmissionStatus, timeout=timeout
        )

    async def resolve_unknown(
        self, params: PromptResolveUnknownParams, *, timeout: float = 30
    ) -> AdmissionStatus:
        """Acknowledge a turn lost across an owner restart; the FIFO behind it
        resumes. Never requeues the lost input."""
        return await self._call(
            "prompt.resolve_unknown", params, AdmissionStatus, timeout=timeout
        )

    async def steer_queued(
        self, params: CanonicalSteerQueuedParams, *, timeout: float = 30
    ) -> AdmissionStatus:
        """Hand a still-queued admission's text to the running turn's agent as a
        steer. The admission reads 'started' with that turn (pending snapshots
        mark it 'steering') and never runs on its own; it settles terminal
        'steered' when the turn completes with its text, else 'interrupted' (its
        completion frame says 'cancelled', as an interrupted turn's does); a
        text the turn never consumed goes back to its queue place. Refusals:
        admission_started, session_idle, steer_unavailable (no agent to take it:
        the admission stays queued), unsupported_control, not_found."""
        return await self._call(
            "prompt.steer_queued", params, AdmissionStatus, timeout=timeout
        )

    @overload
    async def submit(
        self, params: PromptSubmitParams, *, timeout: float = 30
    ) -> PromptSubmitResult: ...
    @overload
    async def submit(
        self, params: CanonicalSubmitParams, *, timeout: float = 30
    ) -> CanonicalSubmitResult: ...
    async def submit(
        self, params: PromptSubmitParams | CanonicalSubmitParams, *, timeout: float = 30
    ) -> PromptSubmitResult | CanonicalSubmitResult:
        """Send a user turn to a live session; busy sessions queue / steer /
        redirect instead of refusing."""
        return await self._call(
            "prompt.submit",
            params,
            (PromptSubmitResult, CanonicalSubmitResult),
            timeout=timeout,
        )
