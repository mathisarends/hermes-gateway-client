# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from typing import overload

from hermes_gateway_client.models import (
    CanonicalControlParams,
    CanonicalCorrectionParams,
    CanonicalCorrectionResult,
    CanonicalCreateParams,
    CanonicalEventsParams,
    CanonicalEventsResult,
    CanonicalListParams,
    CanonicalListResult,
    CanonicalResumeParams,
    CanonicalSessionHandle,
    CanonicalSessionInfo,
    CanonicalSessionInfoParams,
    CanonicalSnapshot,
    SessionAccountUsage,
    SessionAccountUsageParams,
    SessionActivateParams,
    SessionActivateResult,
    SessionActiveListParams,
    SessionActiveListResult,
    SessionArchiveParams,
    SessionArchiveResult,
    SessionAutomationParams,
    SessionAutomationResult,
    SessionBranchParams,
    SessionBranchResult,
    SessionBranchStoredParams,
    SessionBranchStoredResult,
    SessionBranchWholeParams,
    SessionBranchWholeResult,
    SessionCloseParams,
    SessionCloseResult,
    SessionCompressParams,
    SessionCompressResult,
    SessionContextBreakdownParams,
    SessionContextBreakdownResult,
    SessionControlParams,
    SessionControlReadParams,
    SessionControlReadResult,
    SessionControlResult,
    SessionCorrectionParams,
    SessionCorrectionResult,
    SessionCreateParams,
    SessionCreateResult,
    SessionCwdSetParams,
    SessionCwdSetResult,
    SessionDeleteParams,
    SessionDeleteResult,
    SessionDetachParams,
    SessionDetachResult,
    SessionEventsSinceParams,
    SessionEventsSinceResult,
    SessionEventsStatsParams,
    SessionEventsStatsResult,
    SessionExportParams,
    SessionExportResult,
    SessionForeignIdParams,
    SessionForeignImportResult,
    SessionForeignListParams,
    SessionForeignListResult,
    SessionForeignPreviewResult,
    SessionHistoryParams,
    SessionHistoryResult,
    SessionInterruptParams,
    SessionInterruptResult,
    SessionListParams,
    SessionListResult,
    SessionMostRecentParams,
    SessionMostRecentResult,
    SessionMutateParams,
    SessionMutateResult,
    SessionPruneParams,
    SessionPruneResult,
    SessionResumeParams,
    SessionResumeResult,
    SessionSaveParams,
    SessionSaveResult,
    SessionSetHiddenParams,
    SessionSetHiddenResult,
    SessionStats,
    SessionStatsParams,
    SessionStatusParams,
    SessionStatusResult,
    SessionTitleParams,
    SessionTitleResult,
    SessionUndoParams,
    SessionUndoResult,
    SessionUsageParams,
    SessionUsageResult,
    SessionWorkspaceMoveParams,
    SessionWorkspaceMoveResult,
    StoredTranscriptParams,
    StoredTranscriptResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class SessionAPI(RpcNamespace):
    async def account_usage(
        self, params: SessionAccountUsageParams, *, timeout: float = 30
    ) -> SessionAccountUsage:
        """The /usage account blocks for this session's route: provider plan
        limits, then the Nous balance."""
        return await self._call(
            "session.account_usage", params, SessionAccountUsage, timeout=timeout
        )

    async def activate(
        self, params: SessionActivateParams, *, timeout: float = 30
    ) -> SessionActivateResult:
        """Attach the frontend to a live session without closing the previously
        focused one."""
        return await self._call(
            "session.activate", params, SessionActivateResult, timeout=timeout
        )

    async def active_list(
        self, params: SessionActiveListParams | None = None, *, timeout: float = 30
    ) -> SessionActiveListResult:
        """Live sessions in this process, insertion order (not a DB browser)."""
        return await self._call(
            "session.active_list", params, SessionActiveListResult, timeout=timeout
        )

    async def archive(
        self, params: SessionArchiveParams | None = None, *, timeout: float = 30
    ) -> SessionArchiveResult:
        """Set/clear archived (soft-hide, messages kept) on a session + lineage;
        Desktop PATCH parity."""
        return await self._call(
            "session.archive", params, SessionArchiveResult, timeout=timeout
        )

    async def automation(
        self, params: SessionAutomationParams, *, timeout: float = 30
    ) -> SessionAutomationResult:
        """The classic CLI's /goal, /subgoal, /loop, /heartbeat manager calls
        (state writes, the goal judge, quality gates), run by the owner on the
        session's row."""
        return await self._call(
            "session.automation", params, SessionAutomationResult, timeout=timeout
        )

    async def branch(
        self, params: SessionBranchParams, *, timeout: float = 30
    ) -> SessionBranchResult:
        """Fork a live session into a new stored child that shares the parent's
        history so far."""
        return await self._call(
            "session.branch", params, SessionBranchResult, timeout=timeout
        )

    async def branch_stored(
        self, params: SessionBranchStoredParams, *, timeout: float = 30
    ) -> SessionBranchStoredResult:
        """Whole-session branch of a stored parent: the owning backend reads and
        copies the transcript, which never crosses the wire (a separate method
        so an older gateway fails loudly, not with an empty branch)."""
        return await self._call(
            "session.branch_stored", params, SessionBranchStoredResult, timeout=timeout
        )

    async def branch_whole(
        self, params: SessionBranchWholeParams, *, timeout: float = 30
    ) -> SessionBranchWholeResult:
        """session.branch of the whole history without echoing the copied
        transcript back."""
        return await self._call(
            "session.branch_whole", params, SessionBranchWholeResult, timeout=timeout
        )

    async def close(
        self, params: SessionCloseParams, *, timeout: float = 30
    ) -> SessionCloseResult:
        """Tear down a live session (its stored row stays resumable)."""
        return await self._call(
            "session.close", params, SessionCloseResult, timeout=timeout
        )

    async def compress(
        self, params: SessionCompressParams, *, timeout: float = 30
    ) -> SessionCompressResult:
        """Manual /compress of an idle session, optionally focused on a topic."""
        return await self._call(
            "session.compress", params, SessionCompressResult, timeout=timeout
        )

    async def context_breakdown(
        self, params: SessionContextBreakdownParams, *, timeout: float = 30
    ) -> SessionContextBreakdownResult:
        """Cursor-style split of the context window by category."""
        return await self._call(
            "session.context_breakdown",
            params,
            SessionContextBreakdownResult,
            timeout=timeout,
        )

    async def control(
        self, params: SessionControlParams, *, timeout: float = 30
    ) -> SessionControlResult:
        """Run one allowlisted goal / loop / subgoal / heartbeat action and return
        the exact resulting snapshot."""
        return await self._call(
            "session.control", params, SessionControlResult, timeout=timeout
        )

    async def control_read(
        self, params: SessionControlReadParams, *, timeout: float = 30
    ) -> SessionControlReadResult:
        """Stable, allowlisted snapshot of one live session's goal / loop /
        heartbeat state."""
        return await self._call(
            "session.control.read", params, SessionControlReadResult, timeout=timeout
        )

    @overload
    async def create(
        self, params: SessionCreateParams, *, timeout: float = 30
    ) -> SessionCreateResult: ...
    @overload
    async def create(
        self, params: CanonicalCreateParams, *, timeout: float = 30
    ) -> CanonicalSnapshot: ...
    async def create(
        self,
        params: SessionCreateParams | CanonicalCreateParams,
        *,
        timeout: float = 30,
    ) -> SessionCreateResult | CanonicalSnapshot:
        """Mint a live session (agent builds after the reply); a DB row appears on
        the first prompt unless seeded."""
        return await self._call(
            "session.create",
            params,
            (SessionCreateResult, CanonicalSnapshot),
            timeout=timeout,
        )

    async def cwd_set(
        self, params: SessionCwdSetParams, *, timeout: float = 30
    ) -> SessionCwdSetResult:
        """Change a live, idle session's working directory."""
        return await self._call(
            "session.cwd.set", params, SessionCwdSetResult, timeout=timeout
        )

    async def delete(
        self, params: SessionDeleteParams, *, timeout: float = 30
    ) -> SessionDeleteResult:
        """Delete a stored session + transcripts; refused while it is live here."""
        return await self._call(
            "session.delete", params, SessionDeleteResult, timeout=timeout
        )

    async def detach(
        self, params: SessionDetachParams, *, timeout: float = 30
    ) -> SessionDetachResult:
        """Drop this connection's subscription; a stale subscription id answers
        detached=false. end_reason (snake_case): the viewer is closing the
        conversation; the last viewer leaving an idle local session ends its row
        with that reason."""
        return await self._call(
            "session.detach", params, SessionDetachResult, timeout=timeout
        )

    @overload
    async def events_since(
        self, params: SessionEventsSinceParams, *, timeout: float = 30
    ) -> SessionEventsSinceResult: ...
    @overload
    async def events_since(
        self, params: CanonicalEventsParams, *, timeout: float = 30
    ) -> CanonicalEventsResult: ...
    async def events_since(
        self,
        params: SessionEventsSinceParams | CanonicalEventsParams,
        *,
        timeout: float = 30,
    ) -> SessionEventsSinceResult | CanonicalEventsResult:
        """Replay events after a seq watermark on WS reconnect; truncated means
        refetch state."""
        return await self._call(
            "session.events.since",
            params,
            (SessionEventsSinceResult, CanonicalEventsResult),
            timeout=timeout,
        )

    async def events_stats(
        self, params: SessionEventsStatsParams | None = None, *, timeout: float = 30
    ) -> SessionEventsStatsResult:
        """Replay-buffer occupancy telemetry (ops/debug)."""
        return await self._call(
            "session.events.stats", params, SessionEventsStatsResult, timeout=timeout
        )

    async def export(
        self, params: SessionExportParams, *, timeout: float = 30
    ) -> SessionExportResult:
        """The /save transcript rendered for the client to write (the gateway
        writes nothing)."""
        return await self._call(
            "session.export", params, SessionExportResult, timeout=timeout
        )

    async def foreign_import(
        self, params: SessionForeignIdParams | None = None, *, timeout: float = 30
    ) -> SessionForeignImportResult:
        """Import a foreign session into this profile's history (idempotent per
        origin)."""
        return await self._call(
            "session.foreign.import",
            params,
            SessionForeignImportResult,
            timeout=timeout,
        )

    async def foreign_list(
        self, params: SessionForeignListParams | None = None, *, timeout: float = 30
    ) -> SessionForeignListResult:
        """One page of Claude Code / Codex sessions found on the serving backend."""
        return await self._call(
            "session.foreign.list", params, SessionForeignListResult, timeout=timeout
        )

    async def foreign_preview(
        self, params: SessionForeignIdParams | None = None, *, timeout: float = 30
    ) -> SessionForeignPreviewResult:
        """Preview a foreign session's tail before importing it."""
        return await self._call(
            "session.foreign.preview",
            params,
            SessionForeignPreviewResult,
            timeout=timeout,
        )

    async def history(
        self, params: SessionHistoryParams, *, timeout: float = 30
    ) -> SessionHistoryResult:
        """The durable display transcript (ancestors included, row ids attached)."""
        return await self._call(
            "session.history", params, SessionHistoryResult, timeout=timeout
        )

    async def info(
        self, params: CanonicalSessionInfoParams, *, timeout: float = 30
    ) -> CanonicalSessionInfo:
        """Frozen launch policy projection of one local session."""
        return await self._call(
            "session.info", params, CanonicalSessionInfo, timeout=timeout
        )

    @overload
    async def interrupt(
        self, params: SessionInterruptParams, *, timeout: float = 30
    ) -> SessionInterruptResult: ...
    @overload
    async def interrupt(
        self, params: CanonicalControlParams, *, timeout: float = 30
    ) -> CanonicalSessionHandle: ...
    async def interrupt(
        self,
        params: SessionInterruptParams | CanonicalControlParams,
        *,
        timeout: float = 30,
    ) -> SessionInterruptResult | CanonicalSessionHandle:
        """Stop the running turn (and streaming TTS); retires the crash-recovery
        marker."""
        return await self._call(
            "session.interrupt",
            params,
            (SessionInterruptResult, CanonicalSessionHandle),
            timeout=timeout,
        )

    @overload
    async def list(
        self, params: SessionListParams, *, timeout: float = 30
    ) -> SessionListResult: ...
    @overload
    async def list(
        self, params: CanonicalListParams, *, timeout: float = 30
    ) -> CanonicalListResult: ...
    async def list(
        self, params: SessionListParams | CanonicalListParams, *, timeout: float = 30
    ) -> SessionListResult | CanonicalListResult:
        """Human-facing stored sessions, most recent first (sub-agent / kanban
        sources denied)."""
        return await self._call(
            "session.list",
            params,
            (SessionListResult, CanonicalListResult),
            timeout=timeout,
        )

    async def most_recent(
        self, params: SessionMostRecentParams | None = None, *, timeout: float = 30
    ) -> SessionMostRecentResult:
        """Most recent human-facing session; errors fold into a null session_id."""
        return await self._call(
            "session.most_recent", params, SessionMostRecentResult, timeout=timeout
        )

    async def mutate(
        self, params: SessionMutateParams, *, timeout: float = 30
    ) -> SessionMutateResult:
        """Revision-fenced, retry-idempotent session edit (rename, archive,
        sidebar, branch, delete, rewind, reset, model, reasoning, workspace,
        edit_policy, compress, import)."""
        return await self._call(
            "session.mutate", params, SessionMutateResult, timeout=timeout
        )

    async def prune(
        self, params: SessionPruneParams | None = None, *, timeout: float = 30
    ) -> SessionPruneResult:
        """Local operator only: the owner deletes the ended sessions `hermes
        sessions prune` selected, skipping busy sessions and retained reset
        owners."""
        return await self._call(
            "session.prune", params, SessionPruneResult, timeout=timeout
        )

    @overload
    async def redirect(
        self, params: SessionCorrectionParams, *, timeout: float = 30
    ) -> SessionCorrectionResult: ...
    @overload
    async def redirect(
        self, params: CanonicalCorrectionParams, *, timeout: float = 30
    ) -> CanonicalCorrectionResult: ...
    async def redirect(
        self,
        params: SessionCorrectionParams | CanonicalCorrectionParams,
        *,
        timeout: float = 30,
    ) -> SessionCorrectionResult | CanonicalCorrectionResult:
        """Redirect the active turn (queued for the next turn while the agent is
        still building)."""
        return await self._call(
            "session.redirect",
            params,
            (SessionCorrectionResult, CanonicalCorrectionResult),
            timeout=timeout,
        )

    @overload
    async def resume(
        self, params: SessionResumeParams, *, timeout: float = 30
    ) -> SessionResumeResult: ...
    @overload
    async def resume(
        self, params: CanonicalResumeParams, *, timeout: float = 30
    ) -> CanonicalSnapshot: ...
    async def resume(
        self,
        params: SessionResumeParams | CanonicalResumeParams,
        *,
        timeout: float = 30,
    ) -> SessionResumeResult | CanonicalSnapshot:
        """Attach to a stored session: reuse it if live here, else lazy / deferred
        / cold / eager rebuild."""
        return await self._call(
            "session.resume",
            params,
            (SessionResumeResult, CanonicalSnapshot),
            timeout=timeout,
        )

    async def save(
        self, params: SessionSaveParams, *, timeout: float = 30
    ) -> SessionSaveResult:
        """Export the transcript to ~/.hermes/sessions/saved (classic /save)."""
        return await self._call(
            "session.save", params, SessionSaveResult, timeout=timeout
        )

    async def set_hidden(
        self, params: SessionSetHiddenParams, *, timeout: float = 30
    ) -> SessionSetHiddenResult:
        """Set/clear hidden (out of the default list, still resumable by its owner)
        on a session + lineage."""
        return await self._call(
            "session.set_hidden", params, SessionSetHiddenResult, timeout=timeout
        )

    async def stats(
        self, params: SessionStatsParams, *, timeout: float = 30
    ) -> SessionStats:
        """The session.usage dict on demand: what main's classic CLI read off its
        agent."""
        return await self._call("session.stats", params, SessionStats, timeout=timeout)

    async def status(
        self, params: SessionStatusParams, *, timeout: float = 30
    ) -> SessionStatusResult:
        """Rendered /status text for the session."""
        return await self._call(
            "session.status", params, SessionStatusResult, timeout=timeout
        )

    @overload
    async def steer(
        self, params: SessionCorrectionParams, *, timeout: float = 30
    ) -> SessionCorrectionResult: ...
    @overload
    async def steer(
        self, params: CanonicalCorrectionParams, *, timeout: float = 30
    ) -> CanonicalCorrectionResult: ...
    async def steer(
        self,
        params: SessionCorrectionParams | CanonicalCorrectionParams,
        *,
        timeout: float = 30,
    ) -> SessionCorrectionResult | CanonicalCorrectionResult:
        """Inject text into the next tool result without interrupting the turn."""
        return await self._call(
            "session.steer",
            params,
            (SessionCorrectionResult, CanonicalCorrectionResult),
            timeout=timeout,
        )

    async def title(
        self, params: SessionTitleParams, *, timeout: float = 30
    ) -> SessionTitleResult:
        """Read or set a live session's title; a title set before the row exists is
        queued."""
        return await self._call(
            "session.title", params, SessionTitleResult, timeout=timeout
        )

    async def transcript(
        self, params: StoredTranscriptParams, *, timeout: float = 30
    ) -> StoredTranscriptResult:
        """One page of a stored conversation's display rows across its compression
        lineage (live rows and rows a compaction archived, each logical message
        once, and each compaction handoff as a `row_kind: 'compaction'` row at
        its position), from the oldest or the newest. Never attaches the caller.
        A page holds at most `limit` (1-500) rows, compaction rows included,
        plus up to 64 tool results of the call at its edge, and at most 2 MiB of
        JSON, cut between tool groups (a single larger row keeps only its role,
        kind, time, ids and the head of its text, and carries `truncated`).
        Oldest order: read on until a page is empty, then poll with the same
        `next_cursor` for the rows written since; `reset: true` means the rows
        the cursor covered changed shape, so the reply starts again from the
        first page. Latest order: read on until `next_cursor` is null; its
        cursor stays valid across later compactions and turns. A rotated lineage
        past `sessions.max_resume_messages` pages only its current segment (a
        cursor from before it crossed, or a latest-order cursor from before a
        compaction rotated that segment, answers `reset: true`). With
        `subagent_id`: a delegated child of the session (running: through the
        parent's roster; finished: through its stored row, when its ancestry
        reaches this conversation); a foreign or unknown child is `available:
        false`. Refusals: invalid_params (a cursor issued for another session,
        child or order, or not by this read), not_found, permission_denied,
        profile_mismatch."""
        return await self._call(
            "session.transcript", params, StoredTranscriptResult, timeout=timeout
        )

    async def undo(
        self, params: SessionUndoParams, *, timeout: float = 30
    ) -> SessionUndoResult:
        """Drop the last user turn (and everything after it) from an idle session."""
        return await self._call(
            "session.undo", params, SessionUndoResult, timeout=timeout
        )

    async def usage(
        self, params: SessionUsageParams, *, timeout: float = 30
    ) -> SessionUsageResult:
        """Token / context / cost counters for the session (+ Nous credit lines
        when available)."""
        return await self._call(
            "session.usage", params, SessionUsageResult, timeout=timeout
        )

    async def workspace_move(
        self, params: SessionWorkspaceMoveParams, *, timeout: float = 30
    ) -> SessionWorkspaceMoveResult:
        """Re-home a stored session's workspace; git identity is replaced and a
        live agent follows."""
        return await self._call(
            "session.workspace.move",
            params,
            SessionWorkspaceMoveResult,
            timeout=timeout,
        )
