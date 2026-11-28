# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import PdfAttachParams, PdfAttachResult
from hermes_gateway_client.rpc import RpcNamespace


class PdfAPI(RpcNamespace):
    async def attach(
        self, params: PdfAttachParams, *, timeout: float = 30
    ) -> PdfAttachResult:
        """Render a PDF's pages to PNG and queue them as images for the next turn."""
        return await self._call("pdf.attach", params, PdfAttachResult, timeout=timeout)
