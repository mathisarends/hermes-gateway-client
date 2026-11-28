# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast, overload

from .. import models
from ._base import Namespace


class SessionAPI(Namespace):
    async def account_usage(
        self, params: models.SessionAccountUsageParams, *, timeout: float = 30
    ) -> models.SessionAccountUsage:
        return cast(
            models.SessionAccountUsage,
            await self._invoke("session.account_usage", params, timeout),
        )

    async def activate(
        self, params: models.SessionActivateParams, *, timeout: float = 30
    ) -> models.SessionActivateResult:
        return cast(
            models.SessionActivateResult,
            await self._invoke("session.activate", params, timeout),
        )

    async def active_list(
        self, params: models.SessionActiveListParams, *, timeout: float = 30
    ) -> models.SessionActiveListResult:
        return cast(
            models.SessionActiveListResult,
            await self._invoke("session.active_list", params, timeout),
        )

    async def archive(
        self, params: models.SessionArchiveParams, *, timeout: float = 30
    ) -> models.SessionArchiveResult:
        return cast(
            models.SessionArchiveResult,
            await self._invoke("session.archive", params, timeout),
        )

    async def automation(
        self, params: models.SessionAutomationParams, *, timeout: float = 30
    ) -> models.SessionAutomationResult:
        return cast(
            models.SessionAutomationResult,
            await self._invoke("session.automation", params, timeout),
        )

    async def branch(
        self, params: models.SessionBranchParams, *, timeout: float = 30
    ) -> models.SessionBranchResult:
        return cast(
            models.SessionBranchResult,
            await self._invoke("session.branch", params, timeout),
        )

    async def branch_stored(
        self, params: models.SessionBranchStoredParams, *, timeout: float = 30
    ) -> models.SessionBranchStoredResult:
        return cast(
            models.SessionBranchStoredResult,
            await self._invoke("session.branch_stored", params, timeout),
        )

    async def branch_whole(
        self, params: models.SessionBranchWholeParams, *, timeout: float = 30
    ) -> models.SessionBranchWholeResult:
        return cast(
            models.SessionBranchWholeResult,
            await self._invoke("session.branch_whole", params, timeout),
        )

    async def close(
        self, params: models.SessionCloseParams, *, timeout: float = 30
    ) -> models.SessionCloseResult:
        return cast(
            models.SessionCloseResult,
            await self._invoke("session.close", params, timeout),
        )

    async def compress(
        self, params: models.SessionCompressParams, *, timeout: float = 30
    ) -> models.SessionCompressResult:
        return cast(
            models.SessionCompressResult,
            await self._invoke("session.compress", params, timeout),
        )

    async def context_breakdown(
        self, params: models.SessionContextBreakdownParams, *, timeout: float = 30
    ) -> models.SessionContextBreakdownResult:
        return cast(
            models.SessionContextBreakdownResult,
            await self._invoke("session.context_breakdown", params, timeout),
        )

    async def control(
        self, params: models.SessionControlParams, *, timeout: float = 30
    ) -> models.SessionControlResult:
        return cast(
            models.SessionControlResult,
            await self._invoke("session.control", params, timeout),
        )

    async def control_read(
        self, params: models.SessionControlReadParams, *, timeout: float = 30
    ) -> models.SessionControlReadResult:
        return cast(
            models.SessionControlReadResult,
            await self._invoke("session.control.read", params, timeout),
        )

    @overload
    async def create(
        self, params: models.SessionCreateParams, *, timeout: float = 30
    ) -> models.SessionCreateResult: ...
    @overload
    async def create(
        self, params: models.CanonicalCreateParams, *, timeout: float = 30
    ) -> models.CanonicalSnapshot: ...
    async def create(
        self,
        params: models.SessionCreateParams | models.CanonicalCreateParams,
        *,
        timeout: float = 30,
    ) -> models.SessionCreateResult | models.CanonicalSnapshot:
        return cast(
            models.SessionCreateResult | models.CanonicalSnapshot,
            await self._invoke("session.create", params, timeout),
        )

    async def cwd_set(
        self, params: models.SessionCwdSetParams, *, timeout: float = 30
    ) -> models.SessionCwdSetResult:
        return cast(
            models.SessionCwdSetResult,
            await self._invoke("session.cwd.set", params, timeout),
        )

    async def delete(
        self, params: models.SessionDeleteParams, *, timeout: float = 30
    ) -> models.SessionDeleteResult:
        return cast(
            models.SessionDeleteResult,
            await self._invoke("session.delete", params, timeout),
        )

    async def detach(
        self, params: models.SessionDetachParams, *, timeout: float = 30
    ) -> models.SessionDetachResult:
        return cast(
            models.SessionDetachResult,
            await self._invoke("session.detach", params, timeout),
        )

    @overload
    async def events_since(
        self, params: models.SessionEventsSinceParams, *, timeout: float = 30
    ) -> models.SessionEventsSinceResult: ...
    @overload
    async def events_since(
        self, params: models.CanonicalEventsParams, *, timeout: float = 30
    ) -> models.CanonicalEventsResult: ...
    async def events_since(
        self,
        params: models.SessionEventsSinceParams | models.CanonicalEventsParams,
        *,
        timeout: float = 30,
    ) -> models.SessionEventsSinceResult | models.CanonicalEventsResult:
        return cast(
            models.SessionEventsSinceResult | models.CanonicalEventsResult,
            await self._invoke("session.events.since", params, timeout),
        )

    async def events_stats(
        self, params: models.SessionEventsStatsParams, *, timeout: float = 30
    ) -> models.SessionEventsStatsResult:
        return cast(
            models.SessionEventsStatsResult,
            await self._invoke("session.events.stats", params, timeout),
        )

    async def export(
        self, params: models.SessionExportParams, *, timeout: float = 30
    ) -> models.SessionExportResult:
        return cast(
            models.SessionExportResult,
            await self._invoke("session.export", params, timeout),
        )

    async def foreign_import(
        self, params: models.SessionForeignIdParams, *, timeout: float = 30
    ) -> models.SessionForeignImportResult:
        return cast(
            models.SessionForeignImportResult,
            await self._invoke("session.foreign.import", params, timeout),
        )

    async def foreign_list(
        self, params: models.SessionForeignListParams, *, timeout: float = 30
    ) -> models.SessionForeignListResult:
        return cast(
            models.SessionForeignListResult,
            await self._invoke("session.foreign.list", params, timeout),
        )

    async def foreign_preview(
        self, params: models.SessionForeignIdParams, *, timeout: float = 30
    ) -> models.SessionForeignPreviewResult:
        return cast(
            models.SessionForeignPreviewResult,
            await self._invoke("session.foreign.preview", params, timeout),
        )

    async def history(
        self, params: models.SessionHistoryParams, *, timeout: float = 30
    ) -> models.SessionHistoryResult:
        return cast(
            models.SessionHistoryResult,
            await self._invoke("session.history", params, timeout),
        )

    async def info(
        self, params: models.CanonicalSessionInfoParams, *, timeout: float = 30
    ) -> models.CanonicalSessionInfo:
        return cast(
            models.CanonicalSessionInfo,
            await self._invoke("session.info", params, timeout),
        )

    @overload
    async def interrupt(
        self, params: models.SessionInterruptParams, *, timeout: float = 30
    ) -> models.SessionInterruptResult: ...
    @overload
    async def interrupt(
        self, params: models.CanonicalControlParams, *, timeout: float = 30
    ) -> models.CanonicalSessionHandle: ...
    async def interrupt(
        self,
        params: models.SessionInterruptParams | models.CanonicalControlParams,
        *,
        timeout: float = 30,
    ) -> models.SessionInterruptResult | models.CanonicalSessionHandle:
        return cast(
            models.SessionInterruptResult | models.CanonicalSessionHandle,
            await self._invoke("session.interrupt", params, timeout),
        )

    @overload
    async def list(
        self, params: models.SessionListParams, *, timeout: float = 30
    ) -> models.SessionListResult: ...
    @overload
    async def list(
        self, params: models.CanonicalListParams, *, timeout: float = 30
    ) -> models.CanonicalListResult: ...
    async def list(
        self,
        params: models.SessionListParams | models.CanonicalListParams,
        *,
        timeout: float = 30,
    ) -> models.SessionListResult | models.CanonicalListResult:
        return cast(
            models.SessionListResult | models.CanonicalListResult,
            await self._invoke("session.list", params, timeout),
        )

    async def most_recent(
        self, params: models.SessionMostRecentParams, *, timeout: float = 30
    ) -> models.SessionMostRecentResult:
        return cast(
            models.SessionMostRecentResult,
            await self._invoke("session.most_recent", params, timeout),
        )

    async def mutate(
        self, params: models.SessionMutateParams, *, timeout: float = 30
    ) -> models.SessionMutateResult:
        return cast(
            models.SessionMutateResult,
            await self._invoke("session.mutate", params, timeout),
        )

    async def prune(
        self, params: models.SessionPruneParams, *, timeout: float = 30
    ) -> models.SessionPruneResult:
        return cast(
            models.SessionPruneResult,
            await self._invoke("session.prune", params, timeout),
        )

    @overload
    async def redirect(
        self, params: models.SessionCorrectionParams, *, timeout: float = 30
    ) -> models.SessionCorrectionResult: ...
    @overload
    async def redirect(
        self, params: models.CanonicalCorrectionParams, *, timeout: float = 30
    ) -> models.CanonicalCorrectionResult: ...
    async def redirect(
        self,
        params: models.SessionCorrectionParams | models.CanonicalCorrectionParams,
        *,
        timeout: float = 30,
    ) -> models.SessionCorrectionResult | models.CanonicalCorrectionResult:
        return cast(
            models.SessionCorrectionResult | models.CanonicalCorrectionResult,
            await self._invoke("session.redirect", params, timeout),
        )

    @overload
    async def resume(
        self, params: models.SessionResumeParams, *, timeout: float = 30
    ) -> models.SessionResumeResult: ...
    @overload
    async def resume(
        self, params: models.CanonicalResumeParams, *, timeout: float = 30
    ) -> models.CanonicalSnapshot: ...
    async def resume(
        self,
        params: models.SessionResumeParams | models.CanonicalResumeParams,
        *,
        timeout: float = 30,
    ) -> models.SessionResumeResult | models.CanonicalSnapshot:
        return cast(
            models.SessionResumeResult | models.CanonicalSnapshot,
            await self._invoke("session.resume", params, timeout),
        )

    async def save(
        self, params: models.SessionSaveParams, *, timeout: float = 30
    ) -> models.SessionSaveResult:
        return cast(
            models.SessionSaveResult,
            await self._invoke("session.save", params, timeout),
        )

    async def set_hidden(
        self, params: models.SessionSetHiddenParams, *, timeout: float = 30
    ) -> models.SessionSetHiddenResult:
        return cast(
            models.SessionSetHiddenResult,
            await self._invoke("session.set_hidden", params, timeout),
        )

    async def stats(
        self, params: models.SessionStatsParams, *, timeout: float = 30
    ) -> models.SessionStats:
        return cast(
            models.SessionStats, await self._invoke("session.stats", params, timeout)
        )

    async def status(
        self, params: models.SessionStatusParams, *, timeout: float = 30
    ) -> models.SessionStatusResult:
        return cast(
            models.SessionStatusResult,
            await self._invoke("session.status", params, timeout),
        )

    @overload
    async def steer(
        self, params: models.SessionCorrectionParams, *, timeout: float = 30
    ) -> models.SessionCorrectionResult: ...
    @overload
    async def steer(
        self, params: models.CanonicalCorrectionParams, *, timeout: float = 30
    ) -> models.CanonicalCorrectionResult: ...
    async def steer(
        self,
        params: models.SessionCorrectionParams | models.CanonicalCorrectionParams,
        *,
        timeout: float = 30,
    ) -> models.SessionCorrectionResult | models.CanonicalCorrectionResult:
        return cast(
            models.SessionCorrectionResult | models.CanonicalCorrectionResult,
            await self._invoke("session.steer", params, timeout),
        )

    async def title(
        self, params: models.SessionTitleParams, *, timeout: float = 30
    ) -> models.SessionTitleResult:
        return cast(
            models.SessionTitleResult,
            await self._invoke("session.title", params, timeout),
        )

    async def transcript(
        self, params: models.StoredTranscriptParams, *, timeout: float = 30
    ) -> models.StoredTranscriptResult:
        return cast(
            models.StoredTranscriptResult,
            await self._invoke("session.transcript", params, timeout),
        )

    async def undo(
        self, params: models.SessionUndoParams, *, timeout: float = 30
    ) -> models.SessionUndoResult:
        return cast(
            models.SessionUndoResult,
            await self._invoke("session.undo", params, timeout),
        )

    async def usage(
        self, params: models.SessionUsageParams, *, timeout: float = 30
    ) -> models.SessionUsageResult:
        return cast(
            models.SessionUsageResult,
            await self._invoke("session.usage", params, timeout),
        )

    async def workspace_move(
        self, params: models.SessionWorkspaceMoveParams, *, timeout: float = 30
    ) -> models.SessionWorkspaceMoveResult:
        return cast(
            models.SessionWorkspaceMoveResult,
            await self._invoke("session.workspace.move", params, timeout),
        )
