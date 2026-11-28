# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    CompletePathParams,
    CompleteSlashParams,
    CompleteSlashResult,
    CompletionItemsResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class CompleteAPI(RpcNamespace):
    async def path(
        self, params: CompletePathParams | None = None, *, timeout: float = 30
    ) -> CompletionItemsResult:
        """Path / @-reference completions for the composer (files, folders,
        profiles, plugin providers)."""
        return await self._call(
            "complete.path", params, CompletionItemsResult, timeout=timeout
        )

    async def slash(
        self, params: CompleteSlashParams | None = None, *, timeout: float = 30
    ) -> CompleteSlashResult:
        """Ranked slash-command / skill completions for a ``/`` token."""
        return await self._call(
            "complete.slash", params, CompleteSlashResult, timeout=timeout
        )
