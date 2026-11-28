# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import AttachedImageResult
from hermes_gateway_client.rpc import RpcNamespace

from .models import ClipboardPasteParams


class ClipboardApi(RpcNamespace):
    async def paste(
        self, params: ClipboardPasteParams, *, timeout: float = 30
    ) -> AttachedImageResult:
        """Save the host clipboard image into the session and queue it for the next
        turn."""
        return await self._call(
            "clipboard.paste", params, AttachedImageResult, timeout=timeout
        )
