# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

import builtins
from enum import StrEnum
from typing import Any, Literal, overload

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import CanonicalClientIdentity
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    CanonicalCorrectionResult,
    CanonicalEventsResult,
    CanonicalListResult,
    CanonicalSessionHandle,
    CanonicalSessionInfo,
    CanonicalSessionInfoParams,
    CanonicalSnapshot,
    SeedMessage,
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
    SessionControlArgs,
    SessionControlParams,
    SessionControlReadParams,
    SessionControlReadResult,
    SessionControlResult,
    SessionCorrectionResult,
    SessionCreateResult,
    SessionCwdSetParams,
    SessionCwdSetResult,
    SessionDeleteParams,
    SessionDeleteResult,
    SessionDetachParams,
    SessionDetachResult,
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
    SessionInterruptResult,
    SessionListResult,
    SessionMostRecentParams,
    SessionMostRecentResult,
    SessionMutateParams,
    SessionMutateResult,
    SessionPruneParams,
    SessionPruneResult,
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


class SessionCommand(StrEnum):
    ACCOUNT_USAGE = "session.account_usage"
    ACTIVATE = "session.activate"
    ACTIVE_LIST = "session.active_list"
    ARCHIVE = "session.archive"
    AUTOMATION = "session.automation"
    BRANCH = "session.branch"
    BRANCH_STORED = "session.branch_stored"
    BRANCH_WHOLE = "session.branch_whole"
    CLOSE = "session.close"
    COMPRESS = "session.compress"
    CONTEXT_BREAKDOWN = "session.context_breakdown"
    CONTROL = "session.control"
    CONTROL_READ = "session.control.read"
    CREATE = "session.create"
    CWD_SET = "session.cwd.set"
    DELETE = "session.delete"
    DETACH = "session.detach"
    EVENTS_SINCE = "session.events.since"
    EVENTS_STATS = "session.events.stats"
    EXPORT = "session.export"
    FOREIGN_IMPORT = "session.foreign.import"
    FOREIGN_LIST = "session.foreign.list"
    FOREIGN_PREVIEW = "session.foreign.preview"
    HISTORY = "session.history"
    INFO = "session.info"
    INTERRUPT = "session.interrupt"
    LIST = "session.list"
    MOST_RECENT = "session.most_recent"
    MUTATE = "session.mutate"
    PRUNE = "session.prune"
    REDIRECT = "session.redirect"
    RESUME = "session.resume"
    SAVE = "session.save"
    SET_HIDDEN = "session.set_hidden"
    STATS = "session.stats"
    STATUS = "session.status"
    STEER = "session.steer"
    TITLE = "session.title"
    TRANSCRIPT = "session.transcript"
    UNDO = "session.undo"
    USAGE = "session.usage"
    WORKSPACE_MOVE = "session.workspace.move"


class SessionApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def account_usage(
        self, *, session_id: str, timeout: float = 30
    ) -> SessionAccountUsage:
        """The /usage account blocks for this session's route: provider plan
        limits, then the Nous balance."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.ACCOUNT_USAGE,
            params=SessionAccountUsageParams.from_fields(session_id=session_id),
            timeout=timeout,
        )
        return decode_result(SessionAccountUsage, rpc_reply)

    async def activate(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        cols: int | None | MISSING = MISSING,
        omit_messages: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionActivateResult:
        """Attach the frontend to a live session without closing the previously
        focused one."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.ACTIVATE,
            params=SessionActivateParams.from_fields(
                session_id=session_id,
                profile=profile,
                cols=cols,
                omit_messages=omit_messages,
            ),
            timeout=timeout,
        )
        return decode_result(SessionActivateResult, rpc_reply)

    async def active_list(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        current_session_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionActiveListResult:
        """Live sessions in this process, insertion order (not a DB browser)."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.ACTIVE_LIST,
            params=SessionActiveListParams.from_fields(
                profile=profile, current_session_id=current_session_id
            ),
            timeout=timeout,
        )
        return decode_result(SessionActiveListResult, rpc_reply)

    async def archive(
        self,
        *,
        session_id: str | None | MISSING = MISSING,
        session_key: str | None | MISSING = MISSING,
        archived: bool | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionArchiveResult:
        """Set/clear archived (soft-hide, messages kept) on a session + lineage;
        Desktop PATCH parity."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.ARCHIVE,
            params=SessionArchiveParams.from_fields(
                session_id=session_id,
                session_key=session_key,
                archived=archived,
                profile=profile,
            ),
            timeout=timeout,
        )
        return decode_result(SessionArchiveResult, rpc_reply)

    async def automation(
        self,
        *,
        session_id: str,
        kind: Literal["goal", "loop", "heartbeat"],
        call: str,
        args: builtins.list[Any] | None | MISSING = MISSING,
        kwargs: dict[str, Any] | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionAutomationResult:
        """The classic CLI's /goal, /subgoal, /loop, /heartbeat manager calls
        (state writes, the goal judge, quality gates), run by the owner on the
        session's row."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.AUTOMATION,
            params=SessionAutomationParams.from_fields(
                session_id=session_id, kind=kind, call=call, args=args, kwargs=kwargs
            ),
            timeout=timeout,
        )
        return decode_result(SessionAutomationResult, rpc_reply)

    async def branch(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        name: str | None | MISSING = MISSING,
        count: int | None | MISSING = MISSING,
        idempotency_key: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionBranchResult:
        """Fork a live session into a new stored child that shares the parent's
        history so far."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.BRANCH,
            params=SessionBranchParams.from_fields(
                session_id=session_id,
                profile=profile,
                name=name,
                count=count,
                idempotency_key=idempotency_key,
            ),
            timeout=timeout,
        )
        return decode_result(SessionBranchResult, rpc_reply)

    async def branch_stored(
        self,
        *,
        parent_session_id: str,
        profile: str | None | MISSING = MISSING,
        cols: int | None | MISSING = MISSING,
        source: str | None | MISSING = MISSING,
        cwd: str | None | MISSING = MISSING,
        idempotency_key: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionBranchStoredResult:
        """Whole-session branch of a stored parent: the owning backend reads and
        copies the transcript, which never crosses the wire (a separate method
        so an older gateway fails loudly, not with an empty branch)."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.BRANCH_STORED,
            params=SessionBranchStoredParams.from_fields(
                parent_session_id=parent_session_id,
                profile=profile,
                cols=cols,
                source=source,
                cwd=cwd,
                idempotency_key=idempotency_key,
            ),
            timeout=timeout,
        )
        return decode_result(SessionBranchStoredResult, rpc_reply)

    async def branch_whole(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        name: str | None | MISSING = MISSING,
        idempotency_key: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionBranchWholeResult:
        """session.branch of the whole history without echoing the copied
        transcript back."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.BRANCH_WHOLE,
            params=SessionBranchWholeParams.from_fields(
                session_id=session_id,
                profile=profile,
                name=name,
                idempotency_key=idempotency_key,
            ),
            timeout=timeout,
        )
        return decode_result(SessionBranchWholeResult, rpc_reply)

    async def close(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionCloseResult:
        """Tear down a live session (its stored row stays resumable)."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.CLOSE,
            params=SessionCloseParams.from_fields(
                session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(SessionCloseResult, rpc_reply)

    async def compress(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        focus_topic: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionCompressResult:
        """Manual /compress of an idle session, optionally focused on a topic."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.COMPRESS,
            params=SessionCompressParams.from_fields(
                session_id=session_id, profile=profile, focus_topic=focus_topic
            ),
            timeout=timeout,
        )
        return decode_result(SessionCompressResult, rpc_reply)

    async def context_breakdown(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionContextBreakdownResult:
        """Cursor-style split of the context window by category."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.CONTEXT_BREAKDOWN,
            params=SessionContextBreakdownParams.from_fields(
                session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(SessionContextBreakdownResult, rpc_reply)

    async def control(
        self,
        *,
        session_id: str,
        action: str,
        profile: str | None | MISSING = MISSING,
        args: SessionControlArgs | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionControlResult:
        """Run one allowlisted goal / loop / subgoal / heartbeat action and return
        the exact resulting snapshot."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.CONTROL,
            params=SessionControlParams.from_fields(
                session_id=session_id, action=action, profile=profile, args=args
            ),
            timeout=timeout,
        )
        return decode_result(SessionControlResult, rpc_reply)

    async def control_read(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionControlReadResult:
        """Stable, allowlisted snapshot of one live session's goal / loop /
        heartbeat state."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.CONTROL_READ,
            params=SessionControlReadParams.from_fields(
                session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(SessionControlReadResult, rpc_reply)

    async def create(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        cols: int | None | MISSING = MISSING,
        source: str
        | None
        | Literal["cli", "tui", "gui", "acp", "tool", "oneshot"]
        | MISSING = MISSING,
        cwd: str | None | MISSING = MISSING,
        cwd_explicit: bool | None | MISSING = MISSING,
        messages: builtins.list[SeedMessage] | None | MISSING = MISSING,
        parent_session_id: str | None | MISSING = MISSING,
        title: str | None | MISSING = MISSING,
        model: str | None | MISSING = MISSING,
        provider: str | None | MISSING = MISSING,
        reasoning_effort: str | None | MISSING = MISSING,
        fast: bool | None | MISSING = MISSING,
        service_tier: str | None | MISSING = MISSING,
        close_on_disconnect: bool | MISSING = MISSING,
        hidden: bool | MISSING = MISSING,
        room_plumbing: bool | MISSING = MISSING,
        follow_profile_config: bool | None | MISSING = MISSING,
        idempotency_key: str | None | MISSING = MISSING,
        request_id: str | None | MISSING = MISSING,
        row_cwd: str | None | MISSING = MISSING,
        base_url: str | None | MISSING = MISSING,
        api_key: str | None | MISSING = MISSING,
        toolsets: builtins.list[str] | None | MISSING = MISSING,
        reasoning: str | None | MISSING = MISSING,
        max_turns: int | str | None | MISSING = MISSING,
        ignore_rules: bool | MISSING = MISSING,
        yolo: bool | MISSING = MISSING,
        safe_mode: bool | MISSING = MISSING,
        ignore_user_config: bool | MISSING = MISSING,
        skills: builtins.list[str] | None | MISSING = MISSING,
        checkpoints: bool | MISSING = MISSING,
        accept_hooks: bool | MISSING = MISSING,
        pass_session_id: bool | MISSING = MISSING,
        editor: dict[str, Any] | None | MISSING = MISSING,
        run_budget: float | None | MISSING = MISSING,
        verbose: bool | MISSING = MISSING,
        client_env: dict[str, str] | None | MISSING = MISSING,
        client: CanonicalClientIdentity | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionCreateResult | CanonicalSnapshot:
        """Mint a live session (agent builds after the reply); a DB row appears on
        the first prompt unless seeded."""
        params_type = self._executor.params_type(SessionCommand.CREATE)
        rpc_reply = await self._executor.execute(
            method=SessionCommand.CREATE,
            params=params_type.from_fields(
                profile=profile,
                cols=cols,
                source=source,
                cwd=cwd,
                cwd_explicit=cwd_explicit,
                messages=messages,
                parent_session_id=parent_session_id,
                title=title,
                model=model,
                provider=provider,
                reasoning_effort=reasoning_effort,
                fast=fast,
                service_tier=service_tier,
                close_on_disconnect=close_on_disconnect,
                hidden=hidden,
                room_plumbing=room_plumbing,
                follow_profile_config=follow_profile_config,
                idempotency_key=idempotency_key,
                request_id=request_id,
                row_cwd=row_cwd,
                base_url=base_url,
                api_key=api_key,
                toolsets=toolsets,
                reasoning=reasoning,
                max_turns=max_turns,
                ignore_rules=ignore_rules,
                yolo=yolo,
                safe_mode=safe_mode,
                ignore_user_config=ignore_user_config,
                skills=skills,
                checkpoints=checkpoints,
                accept_hooks=accept_hooks,
                pass_session_id=pass_session_id,
                editor=editor,
                run_budget=run_budget,
                verbose=verbose,
                client_env=client_env,
                client=client,
            ),
            timeout=timeout,
        )
        return decode_result((SessionCreateResult, CanonicalSnapshot), rpc_reply)

    async def cwd_set(
        self,
        *,
        session_id: str,
        cwd: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionCwdSetResult:
        """Change a live, idle session's working directory."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.CWD_SET,
            params=SessionCwdSetParams.from_fields(
                session_id=session_id, cwd=cwd, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(SessionCwdSetResult, rpc_reply)

    async def delete(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionDeleteResult:
        """Delete a stored session + transcripts; refused while it is live here."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.DELETE,
            params=SessionDeleteParams.from_fields(
                session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(SessionDeleteResult, rpc_reply)

    async def detach(
        self,
        *,
        session_id: str,
        subscription_id: str,
        end_reason: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionDetachResult:
        """Drop this connection's subscription; a stale subscription id answers
        detached=false. end_reason (snake_case): the viewer is closing the
        conversation; the last viewer leaving an idle local session ends its row
        with that reason."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.DETACH,
            params=SessionDetachParams.from_fields(
                session_id=session_id,
                subscription_id=subscription_id,
                end_reason=end_reason,
            ),
            timeout=timeout,
        )
        return decode_result(SessionDetachResult, rpc_reply)

    async def events_since(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        last_seen: int | None | MISSING = MISSING,
        replay_epoch: str | None | MISSING = MISSING,
        last_sequence: int | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionEventsSinceResult | CanonicalEventsResult:
        """Replay events after a seq watermark on WS reconnect; truncated means
        refetch state."""
        params_type = self._executor.params_type(SessionCommand.EVENTS_SINCE)
        rpc_reply = await self._executor.execute(
            method=SessionCommand.EVENTS_SINCE,
            params=params_type.from_fields(
                session_id=session_id,
                profile=profile,
                last_seen=last_seen,
                replay_epoch=replay_epoch,
                last_sequence=last_sequence,
            ),
            timeout=timeout,
        )
        return decode_result(
            (SessionEventsSinceResult, CanonicalEventsResult), rpc_reply
        )

    async def events_stats(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> SessionEventsStatsResult:
        """Replay-buffer occupancy telemetry (ops/debug)."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.EVENTS_STATS,
            params=SessionEventsStatsParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(SessionEventsStatsResult, rpc_reply)

    async def export(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        format: str | MISSING = MISSING,
        redact: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionExportResult:
        """The /save transcript rendered for the client to write (the gateway
        writes nothing)."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.EXPORT,
            params=SessionExportParams.from_fields(
                session_id=session_id, profile=profile, format=format, redact=redact
            ),
            timeout=timeout,
        )
        return decode_result(SessionExportResult, rpc_reply)

    async def foreign_import(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionForeignImportResult:
        """Import a foreign session into this profile's history (idempotent per
        origin)."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.FOREIGN_IMPORT,
            params=SessionForeignIdParams.from_fields(profile=profile, id=id),
            timeout=timeout,
        )
        return decode_result(SessionForeignImportResult, rpc_reply)

    async def foreign_list(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        source: Literal["claude", "codex"] | None | MISSING = MISSING,
        offset: int | None | MISSING = MISSING,
        limit: int | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionForeignListResult:
        """One page of Claude Code / Codex sessions found on the serving backend."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.FOREIGN_LIST,
            params=SessionForeignListParams.from_fields(
                profile=profile, source=source, offset=offset, limit=limit
            ),
            timeout=timeout,
        )
        return decode_result(SessionForeignListResult, rpc_reply)

    async def foreign_preview(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionForeignPreviewResult:
        """Preview a foreign session's tail before importing it."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.FOREIGN_PREVIEW,
            params=SessionForeignIdParams.from_fields(profile=profile, id=id),
            timeout=timeout,
        )
        return decode_result(SessionForeignPreviewResult, rpc_reply)

    async def history(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionHistoryResult:
        """The durable display transcript (ancestors included, row ids attached)."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.HISTORY,
            params=SessionHistoryParams.from_fields(
                session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(SessionHistoryResult, rpc_reply)

    async def info(
        self, *, session_id: str, timeout: float = 30
    ) -> CanonicalSessionInfo:
        """Frozen launch policy projection of one local session."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.INFO,
            params=CanonicalSessionInfoParams.from_fields(session_id=session_id),
            timeout=timeout,
        )
        return decode_result(CanonicalSessionInfo, rpc_reply)

    @overload
    async def interrupt(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        expected_hosted_task_id: str | None | MISSING = MISSING,
        resume: bool | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionInterruptResult: ...
    @overload
    async def interrupt(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        session_id: str,
        execution_generation: int,
        timeout: float = 30,
    ) -> CanonicalSessionHandle: ...
    async def interrupt(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        expected_hosted_task_id: str | None | MISSING = MISSING,
        resume: bool | None | MISSING = MISSING,
        execution_generation: int | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionInterruptResult | CanonicalSessionHandle:
        """Stop the running turn (and streaming TTS); retires the crash-recovery
        marker."""
        params_type = self._executor.params_type(SessionCommand.INTERRUPT)
        rpc_reply = await self._executor.execute(
            method=SessionCommand.INTERRUPT,
            params=params_type.from_fields(
                session_id=session_id,
                profile=profile,
                expected_hosted_task_id=expected_hosted_task_id,
                resume=resume,
                execution_generation=execution_generation,
            ),
            timeout=timeout,
        )
        return decode_result(
            (SessionInterruptResult, CanonicalSessionHandle), rpc_reply
        )

    async def list(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        title: str | None | MISSING = MISSING,
        limit: int | None | MISSING = MISSING,
        include_hidden: bool | MISSING = MISSING,
        scope: Literal["live", "stored"] | MISSING = MISSING,
        workspace: str | None | MISSING = MISSING,
        picker: bool | MISSING = MISSING,
        query: str | None | MISSING = MISSING,
        cursor: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionListResult | CanonicalListResult:
        """Human-facing stored sessions, most recent first (sub-agent / kanban
        sources denied)."""
        params_type = self._executor.params_type(SessionCommand.LIST)
        rpc_reply = await self._executor.execute(
            method=SessionCommand.LIST,
            params=params_type.from_fields(
                profile=profile,
                title=title,
                limit=limit,
                include_hidden=include_hidden,
                scope=scope,
                workspace=workspace,
                picker=picker,
                query=query,
                cursor=cursor,
            ),
            timeout=timeout,
        )
        return decode_result((SessionListResult, CanonicalListResult), rpc_reply)

    async def most_recent(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> SessionMostRecentResult:
        """Most recent human-facing session; errors fold into a null session_id."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.MOST_RECENT,
            params=SessionMostRecentParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(SessionMostRecentResult, rpc_reply)

    async def mutate(
        self,
        *,
        session_id: str,
        request_id: str,
        expected_revision: int,
        operation: str,
        payload: dict[str, Any],
        expected_generation: int | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionMutateResult:
        """Revision-fenced, retry-idempotent session edit (rename, archive,
        sidebar, branch, delete, rewind, reset, model, reasoning, workspace,
        edit_policy, compress, import)."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.MUTATE,
            params=SessionMutateParams.from_fields(
                session_id=session_id,
                request_id=request_id,
                expected_revision=expected_revision,
                operation=operation,
                payload=payload,
                expected_generation=expected_generation,
            ),
            timeout=timeout,
        )
        return decode_result(SessionMutateResult, rpc_reply)

    async def prune(
        self,
        *,
        filters: dict[str, Any] | None | MISSING = MISSING,
        never_active_days: float | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionPruneResult:
        """Local operator only: the owner deletes the ended sessions `hermes
        sessions prune` selected, skipping busy sessions and retained reset
        owners."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.PRUNE,
            params=SessionPruneParams.from_fields(
                filters=filters, never_active_days=never_active_days
            ),
            timeout=timeout,
        )
        return decode_result(SessionPruneResult, rpc_reply)

    @overload
    async def redirect(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        text: str,
        timeout: float = 30,
    ) -> SessionCorrectionResult: ...
    @overload
    async def redirect(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        session_id: str,
        execution_generation: int,
        text: str,
        timeout: float = 30,
    ) -> CanonicalCorrectionResult: ...
    async def redirect(
        self,
        *,
        session_id: str,
        text: str,
        profile: str | None | MISSING = MISSING,
        execution_generation: int | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionCorrectionResult | CanonicalCorrectionResult:
        """Redirect the active turn (queued for the next turn while the agent is
        still building)."""
        params_type = self._executor.params_type(SessionCommand.REDIRECT)
        rpc_reply = await self._executor.execute(
            method=SessionCommand.REDIRECT,
            params=params_type.from_fields(
                session_id=session_id,
                text=text,
                profile=profile,
                execution_generation=execution_generation,
            ),
            timeout=timeout,
        )
        return decode_result(
            (SessionCorrectionResult, CanonicalCorrectionResult), rpc_reply
        )

    async def resume(
        self,
        *,
        session_id: str | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        cols: int | None | MISSING = MISSING,
        source: str | None | MISSING = MISSING,
        lazy: bool | MISSING = MISSING,
        defer_history: bool | MISSING = MISSING,
        omit_messages: bool | MISSING = MISSING,
        eager_build: bool | MISSING = MISSING,
        close_on_disconnect: bool | MISSING = MISSING,
        inline_images: bool | MISSING = MISSING,
        title: str | None | MISSING = MISSING,
        latest: Literal["cli", "tui"] | None | MISSING = MISSING,
        workspace: str | None | MISSING = MISSING,
        editor: dict[str, Any] | None | MISSING = MISSING,
        api_key: str | None | MISSING = MISSING,
        display_projection: bool | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionResumeResult | CanonicalSnapshot:
        """Attach to a stored session: reuse it if live here, else lazy / deferred
        / cold / eager rebuild."""
        params_type = self._executor.params_type(SessionCommand.RESUME)
        rpc_reply = await self._executor.execute(
            method=SessionCommand.RESUME,
            params=params_type.from_fields(
                session_id=session_id,
                profile=profile,
                cols=cols,
                source=source,
                lazy=lazy,
                defer_history=defer_history,
                omit_messages=omit_messages,
                eager_build=eager_build,
                close_on_disconnect=close_on_disconnect,
                inline_images=inline_images,
                title=title,
                latest=latest,
                workspace=workspace,
                editor=editor,
                api_key=api_key,
                display_projection=display_projection,
            ),
            timeout=timeout,
        )
        return decode_result((SessionResumeResult, CanonicalSnapshot), rpc_reply)

    async def save(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionSaveResult:
        """Export the transcript to ~/.hermes/sessions/saved (classic /save)."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.SAVE,
            params=SessionSaveParams.from_fields(
                session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(SessionSaveResult, rpc_reply)

    async def set_hidden(
        self,
        *,
        session_id: str,
        hidden: bool,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionSetHiddenResult:
        """Set/clear hidden (out of the default list, still resumable by its owner)
        on a session + lineage."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.SET_HIDDEN,
            params=SessionSetHiddenParams.from_fields(
                session_id=session_id, hidden=hidden, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(SessionSetHiddenResult, rpc_reply)

    async def stats(self, *, session_id: str, timeout: float = 30) -> SessionStats:
        """The session.usage dict on demand: what main's classic CLI read off its
        agent."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.STATS,
            params=SessionStatsParams.from_fields(session_id=session_id),
            timeout=timeout,
        )
        return decode_result(SessionStats, rpc_reply)

    async def status(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionStatusResult:
        """Rendered /status text for the session."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.STATUS,
            params=SessionStatusParams.from_fields(
                session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(SessionStatusResult, rpc_reply)

    @overload
    async def steer(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        text: str,
        timeout: float = 30,
    ) -> SessionCorrectionResult: ...
    @overload
    async def steer(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        session_id: str,
        execution_generation: int,
        text: str,
        timeout: float = 30,
    ) -> CanonicalCorrectionResult: ...
    async def steer(
        self,
        *,
        session_id: str,
        text: str,
        profile: str | None | MISSING = MISSING,
        execution_generation: int | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionCorrectionResult | CanonicalCorrectionResult:
        """Inject text into the next tool result without interrupting the turn."""
        params_type = self._executor.params_type(SessionCommand.STEER)
        rpc_reply = await self._executor.execute(
            method=SessionCommand.STEER,
            params=params_type.from_fields(
                session_id=session_id,
                text=text,
                profile=profile,
                execution_generation=execution_generation,
            ),
            timeout=timeout,
        )
        return decode_result(
            (SessionCorrectionResult, CanonicalCorrectionResult), rpc_reply
        )

    async def title(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        title: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionTitleResult:
        """Read or set a live session's title; a title set before the row exists is
        queued."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.TITLE,
            params=SessionTitleParams.from_fields(
                session_id=session_id, profile=profile, title=title
            ),
            timeout=timeout,
        )
        return decode_result(SessionTitleResult, rpc_reply)

    async def transcript(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        subagent_id: str | None | MISSING = MISSING,
        cursor: str | None | MISSING = MISSING,
        limit: int | MISSING = MISSING,
        order: Literal["oldest", "latest"] | MISSING = MISSING,
        inline_images: bool | MISSING = MISSING,
        timeout: float = 30,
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
        rpc_reply = await self._executor.execute(
            method=SessionCommand.TRANSCRIPT,
            params=StoredTranscriptParams.from_fields(
                session_id=session_id,
                profile=profile,
                subagent_id=subagent_id,
                cursor=cursor,
                limit=limit,
                order=order,
                inline_images=inline_images,
            ),
            timeout=timeout,
        )
        return decode_result(StoredTranscriptResult, rpc_reply)

    async def undo(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        intent: Literal["retry", "undo"] | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionUndoResult:
        """Drop the last user turn (and everything after it) from an idle session."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.UNDO,
            params=SessionUndoParams.from_fields(
                session_id=session_id, profile=profile, intent=intent
            ),
            timeout=timeout,
        )
        return decode_result(SessionUndoResult, rpc_reply)

    async def usage(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionUsageResult:
        """Token / context / cost counters for the session (+ Nous credit lines
        when available)."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.USAGE,
            params=SessionUsageParams.from_fields(
                session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(SessionUsageResult, rpc_reply)

    async def workspace_move(
        self,
        *,
        session_key: str,
        cwd: str,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> SessionWorkspaceMoveResult:
        """Re-home a stored session's workspace; git identity is replaced and a
        live agent follows."""
        rpc_reply = await self._executor.execute(
            method=SessionCommand.WORKSPACE_MOVE,
            params=SessionWorkspaceMoveParams.from_fields(
                session_key=session_key, cwd=cwd, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(SessionWorkspaceMoveResult, rpc_reply)
