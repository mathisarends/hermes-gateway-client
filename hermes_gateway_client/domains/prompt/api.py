# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Any, Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import AdmissionStatus, TaskIdResult
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    CanonicalAttachment,
    CanonicalModelOverride,
    CanonicalReplaceQueuedParams,
    CanonicalSteerQueuedParams,
    CanonicalSubmitResult,
    CanonicalTurnAuthor,
    PromptCancelParams,
    PromptReceiptParams,
    PromptReceiptResult,
    PromptResolveUnknownParams,
    PromptSubmitResult,
    SideAgentParams,
)


class PromptCommand(StrEnum):
    BACKGROUND = "prompt.background"
    BTW = "prompt.btw"
    CANCEL = "prompt.cancel"
    RECEIPT = "prompt.receipt"
    REPLACE_QUEUED = "prompt.replace_queued"
    RESOLVE_UNKNOWN = "prompt.resolve_unknown"
    STEER_QUEUED = "prompt.steer_queued"
    SUBMIT = "prompt.submit"


class PromptApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def background(
        self,
        *,
        session_id: str,
        text: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> TaskIdResult:
        """Run a task on a fresh agent in the background; the answer arrives as
        background.complete."""
        rpc_reply = await self._executor.execute(
            method=PromptCommand.BACKGROUND,
            params=SideAgentParams.from_fields(
                session_id=session_id, text=text, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(TaskIdResult, rpc_reply)

    async def btw(
        self,
        *,
        session_id: str,
        text: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> TaskIdResult:
        """Side question over a snapshot of the live conversation; the answer
        arrives as btw.complete."""
        rpc_reply = await self._executor.execute(
            method=PromptCommand.BTW,
            params=SideAgentParams.from_fields(
                session_id=session_id, text=text, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(TaskIdResult, rpc_reply)

    async def cancel(
        self, *, session_id: str, admission_id: str, timeout: float = 30
    ) -> AdmissionStatus:
        """Retire a queued admission; a started one is interrupted in the same
        call."""
        rpc_reply = await self._executor.execute(
            method=PromptCommand.CANCEL,
            params=PromptCancelParams.from_fields(
                session_id=session_id, admission_id=admission_id
            ),
            timeout=timeout,
        )
        return decode_result(AdmissionStatus, rpc_reply)

    async def receipt(
        self,
        *,
        session_id: str,
        admission_id: str,
        include_result: bool | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> PromptReceiptResult:
        """Current receipt of one admission the caller submitted (or controls)."""
        rpc_reply = await self._executor.execute(
            method=PromptCommand.RECEIPT,
            params=PromptReceiptParams.from_fields(
                session_id=session_id,
                admission_id=admission_id,
                include_result=include_result,
            ),
            timeout=timeout,
        )
        return decode_result(PromptReceiptResult, rpc_reply)

    async def replace_queued(
        self,
        *,
        session_id: str,
        admission_id: str,
        submission_id: str,
        text: str,
        profile: str | None | MISSING = MISSING,
        attachments: list[CanonicalAttachment] | None | MISSING = MISSING,
        display_kind: Literal["hidden"] | None | MISSING = MISSING,
        title_preview: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> AdmissionStatus:
        """Cancel a still-queued admission and admit the edited prompt as a new
        admission at the back of the FIFO, in one write bound to the replaced
        admission. Refusals: admission_started, admission_conflict (the
        submission_id replaced another admission), queue_full,
        unsupported_control, not_found."""
        rpc_reply = await self._executor.execute(
            method=PromptCommand.REPLACE_QUEUED,
            params=CanonicalReplaceQueuedParams.from_fields(
                session_id=session_id,
                admission_id=admission_id,
                submission_id=submission_id,
                text=text,
                profile=profile,
                attachments=attachments,
                display_kind=display_kind,
                title_preview=title_preview,
            ),
            timeout=timeout,
        )
        return decode_result(AdmissionStatus, rpc_reply)

    async def resolve_unknown(
        self,
        *,
        session_id: str,
        admission_id: str,
        execution_generation: int,
        timeout: float = 30,
    ) -> AdmissionStatus:
        """Acknowledge a turn lost across an owner restart; the FIFO behind it
        resumes. Never requeues the lost input."""
        rpc_reply = await self._executor.execute(
            method=PromptCommand.RESOLVE_UNKNOWN,
            params=PromptResolveUnknownParams.from_fields(
                session_id=session_id,
                admission_id=admission_id,
                execution_generation=execution_generation,
            ),
            timeout=timeout,
        )
        return decode_result(AdmissionStatus, rpc_reply)

    async def steer_queued(
        self,
        *,
        session_id: str,
        admission_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> AdmissionStatus:
        """Hand a still-queued admission's text to the running turn's agent as a
        steer. The admission reads 'started' with that turn (pending snapshots
        mark it 'steering') and never runs on its own; it settles terminal
        'steered' when the turn completes with its text, else 'interrupted' (its
        completion frame says 'cancelled', as an interrupted turn's does); a
        text the turn never consumed goes back to its queue place. Refusals:
        admission_started, session_idle, steer_unavailable (no agent to take it:
        the admission stays queued), unsupported_control, not_found."""
        rpc_reply = await self._executor.execute(
            method=PromptCommand.STEER_QUEUED,
            params=CanonicalSteerQueuedParams.from_fields(
                session_id=session_id, admission_id=admission_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(AdmissionStatus, rpc_reply)

    async def submit(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        text: Any | str = MISSING,
        display_kind: str | None | Literal["hidden"] | MISSING = MISSING,
        interrupted: bool | None | MISSING = MISSING,
        queued: bool | None | MISSING = MISSING,
        surface: str | None | MISSING = MISSING,
        voice_context: str | None | MISSING = MISSING,
        voice_turn: bool | None | MISSING = MISSING,
        title_preview: str | None | MISSING = MISSING,
        truncate_before_user_ordinal: int | None | MISSING = MISSING,
        truncate_before_row_id: int | None | MISSING = MISSING,
        truncate_before_message_id: str | None | MISSING = MISSING,
        confirm_truncate: bool | None | MISSING = MISSING,
        confirm_empty_truncate: bool | None | MISSING = MISSING,
        confirm_deep_truncate: bool | None | MISSING = MISSING,
        rebind_survivor_row_ids: list[int] | None | MISSING = MISSING,
        submission_id: str | None | MISSING = MISSING,
        input_id: str | None | MISSING = MISSING,
        attachments: list[CanonicalAttachment] | None | MISSING = MISSING,
        finite: bool | MISSING = MISSING,
        unattended: bool | MISSING = MISSING,
        turn_author: CanonicalTurnAuthor | None | MISSING = MISSING,
        api_text: str | None | MISSING = MISSING,
        model_override: CanonicalModelOverride | None | MISSING = MISSING,
        clarify_batch: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> PromptSubmitResult | CanonicalSubmitResult:
        """Send a user turn to a live session; busy sessions queue / steer /
        redirect instead of refusing."""
        params_type = self._executor.params_type(PromptCommand.SUBMIT)
        rpc_reply = await self._executor.execute(
            method=PromptCommand.SUBMIT,
            params=params_type.from_fields(
                session_id=session_id,
                profile=profile,
                text=text,
                display_kind=display_kind,
                interrupted=interrupted,
                queued=queued,
                surface=surface,
                voice_context=voice_context,
                voice_turn=voice_turn,
                title_preview=title_preview,
                truncate_before_user_ordinal=truncate_before_user_ordinal,
                truncate_before_row_id=truncate_before_row_id,
                truncate_before_message_id=truncate_before_message_id,
                confirm_truncate=confirm_truncate,
                confirm_empty_truncate=confirm_empty_truncate,
                confirm_deep_truncate=confirm_deep_truncate,
                rebind_survivor_row_ids=rebind_survivor_row_ids,
                submission_id=submission_id,
                input_id=input_id,
                attachments=attachments,
                finite=finite,
                unattended=unattended,
                turn_author=turn_author,
                api_text=api_text,
                model_override=model_override,
                clarify_batch=clarify_batch,
            ),
            timeout=timeout,
        )
        return decode_result((PromptSubmitResult, CanonicalSubmitResult), rpc_reply)
