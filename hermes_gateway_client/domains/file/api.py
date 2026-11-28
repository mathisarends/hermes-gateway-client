# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import FileAttachParams, FileAttachResult, StagedFileUpload


class FileCommand(StrEnum):
    ATTACH = "file.attach"


class FileApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def attach(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        path: str | None | MISSING = MISSING,
        data_url: str | None | MISSING = MISSING,
        name: str | None | MISSING = MISSING,
        staged_upload: StagedFileUpload | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> FileAttachResult:
        """Stage a non-image file into the session workspace and hand back its
        @file: ref."""
        rpc_reply = await self._executor.execute(
            method=FileCommand.ATTACH,
            params=FileAttachParams.from_fields(
                session_id=session_id,
                profile=profile,
                path=path,
                data_url=data_url,
                name=name,
                staged_upload=staged_upload,
            ),
            timeout=timeout,
        )
        return decode_result(FileAttachResult, rpc_reply)
