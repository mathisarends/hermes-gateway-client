# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import CommandsCatalogParams, CommandsCatalogResult
from hermes_gateway_client.rpc import RpcNamespace


class CommandsAPI(RpcNamespace):
    async def catalog(
        self, params: CommandsCatalogParams | None = None, *, timeout: float = 30
    ) -> CommandsCatalogResult:
        """Categorized slash metadata (registry, quick, plugin, skill) for
        completion menus."""
        return await self._call(
            "commands.catalog", params, CommandsCatalogResult, timeout=timeout
        )
