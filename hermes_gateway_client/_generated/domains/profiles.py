# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from typing import overload

from hermes_gateway_client.models import (
    CanonicalProfilesParams,
    CanonicalProfilesResult,
    ProfileNameParams,
    ProfilesConfigureParams,
    ProfilesConfigureResult,
    ProfilesCreateParams,
    ProfilesCreateResult,
    ProfilesDescribeResult,
    ProfilesGetAssetParams,
    ProfilesGetAssetResult,
    ProfilesListParams,
    ProfilesListResult,
    ProfilesSetAssetParams,
    ProfilesSetAssetResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class ProfilesAPI(RpcNamespace):
    async def configure(
        self, params: ProfilesConfigureParams | None = None, *, timeout: float = 30
    ) -> ProfilesConfigureResult:
        """Editor Save: apply any subset of a profile's sections and report each
        one."""
        return await self._call(
            "profiles.configure", params, ProfilesConfigureResult, timeout=timeout
        )

    async def create(
        self, params: ProfilesCreateParams, *, timeout: float = 30
    ) -> ProfilesCreateResult:
        """Create a profile (ws twin of POST /api/profiles), mirroring launch
        credentials by default."""
        return await self._call(
            "profiles.create", params, ProfilesCreateResult, timeout=timeout
        )

    async def describe(
        self, params: ProfileNameParams | None = None, *, timeout: float = 30
    ) -> ProfilesDescribeResult:
        """Everything the profile editor shows: soul, model pin, skills, toolsets,
        MCP servers."""
        return await self._call(
            "profiles.describe", params, ProfilesDescribeResult, timeout=timeout
        )

    async def get_asset(
        self, params: ProfilesGetAssetParams | None = None, *, timeout: float = 30
    ) -> ProfilesGetAssetResult:
        """A profile asset as a data URL."""
        return await self._call(
            "profiles.get_asset", params, ProfilesGetAssetResult, timeout=timeout
        )

    @overload
    async def list(
        self, params: ProfilesListParams, *, timeout: float = 30
    ) -> ProfilesListResult: ...
    @overload
    async def list(
        self, params: CanonicalProfilesParams, *, timeout: float = 30
    ) -> CanonicalProfilesResult: ...
    async def list(
        self,
        params: ProfilesListParams | CanonicalProfilesParams,
        *,
        timeout: float = 30,
    ) -> ProfilesListResult | CanonicalProfilesResult:
        """Roster of profiles with previews so a client paints without N follow-up
        calls."""
        return await self._call(
            "profiles.list",
            params,
            (ProfilesListResult, CanonicalProfilesResult),
            timeout=timeout,
        )

    async def set_asset(
        self, params: ProfilesSetAssetParams | None = None, *, timeout: float = 30
    ) -> ProfilesSetAssetResult:
        """Store or clear a profile asset (avatar) atomically."""
        return await self._call(
            "profiles.set_asset", params, ProfilesSetAssetResult, timeout=timeout
        )
