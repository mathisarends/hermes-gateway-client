# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    CompletePathParams,
    CompleteSlashParams,
    CompleteSlashResult,
    CompletionItemsResult,
)


class CompleteCommand(StrEnum):
    PATH = "complete.path"
    SLASH = "complete.slash"


class CompleteApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def path(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        word: str | None | MISSING = MISSING,
        cwd: str | None | MISSING = MISSING,
        session_id: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> CompletionItemsResult:
        """Path / @-reference completions for the composer (files, folders,
        profiles, plugin providers)."""
        rpc_reply = await self._executor.execute(
            method=CompleteCommand.PATH,
            params=CompletePathParams.from_fields(
                profile=profile, word=word, cwd=cwd, session_id=session_id
            ),
            timeout=timeout,
        )
        return decode_result(CompletionItemsResult, rpc_reply)

    async def slash(
        self,
        *,
        text: str | None | MISSING = MISSING,
        session_id: str | None | MISSING = MISSING,
        profile: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> CompleteSlashResult:
        """Ranked slash-command / skill completions for a ``/`` token."""
        rpc_reply = await self._executor.execute(
            method=CompleteCommand.SLASH,
            params=CompleteSlashParams.from_fields(
                text=text, session_id=session_id, profile=profile
            ),
            timeout=timeout,
        )
        return decode_result(CompleteSlashResult, rpc_reply)
