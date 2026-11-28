# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from enum import StrEnum
from typing import Literal

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import ProfileParams
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import I18nCatalogParams, I18nCatalogResult, I18nLanguagesResult


class I18nCommand(StrEnum):
    CATALOG = "i18n.catalog"
    LANGUAGES = "i18n.languages"


class I18nApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def catalog(
        self,
        *,
        lang: str,
        profile: str | None | MISSING = MISSING,
        surface: Literal["core", "tui", "desktop"] | MISSING = MISSING,
        timeout: float = 30,
    ) -> I18nCatalogResult:
        """Pack + overlay messages for one language and surface; the renderer
        merges them over its bundled catalog."""
        rpc_reply = await self._executor.execute(
            method=I18nCommand.CATALOG,
            params=I18nCatalogParams.from_fields(
                lang=lang, profile=profile, surface=surface
            ),
            timeout=timeout,
        )
        return decode_result(I18nCatalogResult, rpc_reply)

    async def languages(
        self, *, profile: str | None | MISSING = MISSING, timeout: float = 30
    ) -> I18nLanguagesResult:
        """Every language some layer supplies (bundled ∪ user overlay ∪ plugin
        packs), en first."""
        rpc_reply = await self._executor.execute(
            method=I18nCommand.LANGUAGES,
            params=ProfileParams.from_fields(profile=profile),
            timeout=timeout,
        )
        return decode_result(I18nLanguagesResult, rpc_reply)
