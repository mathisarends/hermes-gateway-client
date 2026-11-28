# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import PdfAttachParams, PdfAttachResult


class PdfCommand(StrEnum):
    ATTACH = "pdf.attach"


class PdfApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def attach(
        self,
        *,
        session_id: str,
        profile: str | None | MISSING = MISSING,
        path: str | None | MISSING = MISSING,
        content_base64: str | None | MISSING = MISSING,
        data: str | None | MISSING = MISSING,
        filename: str | None | MISSING = MISSING,
        first_page: int | None | MISSING = MISSING,
        last_page: int | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> PdfAttachResult:
        """Render a PDF's pages to PNG and queue them as images for the next turn."""
        rpc_reply = await self._executor.execute(
            method=PdfCommand.ATTACH,
            params=PdfAttachParams.from_fields(
                session_id=session_id,
                profile=profile,
                path=path,
                content_base64=content_base64,
                data=data,
                filename=filename,
                first_page=first_page,
                last_page=last_page,
            ),
            timeout=timeout,
        )
        return decode_result(PdfAttachResult, rpc_reply)
