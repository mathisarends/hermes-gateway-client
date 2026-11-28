# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    CanonicalConfigGetResult,
    CanonicalConfigSetParams,
    ConfigGetParams,
    ConfigGetResult,
    ConfigSetParams,
    ConfigSetResult,
    ConfigShowParams,
    ConfigShowResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class ConfigAPI(RpcNamespace):
    async def get(
        self, params: ConfigGetParams, *, timeout: float = 30
    ) -> ConfigGetResult | CanonicalConfigGetResult:
        """Read one normalised config value (or the whole effective config) the way
        the UIs render it."""
        return await self._call(
            "config.get",
            params,
            (ConfigGetResult, CanonicalConfigGetResult),
            timeout=timeout,
        )

    async def set(
        self, params: ConfigSetParams | CanonicalConfigSetParams, *, timeout: float = 30
    ) -> ConfigSetResult:
        """Change one config key (persisted or session-scoped) and read back the
        normalised value."""
        return await self._call("config.set", params, ConfigSetResult, timeout=timeout)

    async def show(
        self, params: ConfigShowParams | None = None, *, timeout: float = 30
    ) -> ConfigShowResult:
        """Masked, display-ready config summary (model / agent / environment rows)."""
        return await self._call(
            "config.show", params, ConfigShowResult, timeout=timeout
        )
