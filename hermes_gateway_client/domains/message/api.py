# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import MessageReactParams, MessageReactResult


class MessageCommand(StrEnum):
    REACT = "message.react"


class MessageApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def react(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        row_id: int | None | MISSING = MISSING,
        newest_role: str | None | MISSING = MISSING,
        emoji: str | None | MISSING = MISSING,
        author: Literal["user", "agent"] | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> MessageReactResult:
        """Set/clear one author's emoji reaction on a message; returns the row's
        full reaction list."""
        rpc_reply = await self._executor.execute(
            method=MessageCommand.REACT,
            params=MessageReactParams.from_fields(
                session_id=session_id,
                profile=profile,
                row_id=row_id,
                newest_role=newest_role,
                emoji=emoji,
                author=author,
            ),
            timeout=timeout,
        )
        return decode_result(MessageReactResult, rpc_reply)
