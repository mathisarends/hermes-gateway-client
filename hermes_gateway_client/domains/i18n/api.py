# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcNamespace

from .models import I18nCatalogParams, I18nCatalogResult, I18nLanguagesResult


class I18nApi(RpcNamespace):
    async def catalog(
        self, params: I18nCatalogParams, *, timeout: float = 30
    ) -> I18nCatalogResult:
        """Pack + overlay messages for one language and surface; the renderer
        merges them over its bundled catalog."""
        return await self._call(
            "i18n.catalog", params, I18nCatalogResult, timeout=timeout
        )

    async def languages(
        self, params: ProfileParams | None = None, *, timeout: float = 30
    ) -> I18nLanguagesResult:
        """Every language some layer supplies (bundled ∪ user overlay ∪ plugin
        packs), en first."""
        return await self._call(
            "i18n.languages", params, I18nLanguagesResult, timeout=timeout
        )
