# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import cast, overload

from .. import models
from ._base import Namespace


class ProfilesAPI(Namespace):
    async def configure(
        self, params: models.ProfilesConfigureParams, *, timeout: float = 30
    ) -> models.ProfilesConfigureResult:
        return cast(
            models.ProfilesConfigureResult,
            await self._invoke("profiles.configure", params, timeout),
        )

    async def create(
        self, params: models.ProfilesCreateParams, *, timeout: float = 30
    ) -> models.ProfilesCreateResult:
        return cast(
            models.ProfilesCreateResult,
            await self._invoke("profiles.create", params, timeout),
        )

    async def describe(
        self, params: models.ProfileNameParams, *, timeout: float = 30
    ) -> models.ProfilesDescribeResult:
        return cast(
            models.ProfilesDescribeResult,
            await self._invoke("profiles.describe", params, timeout),
        )

    async def get_asset(
        self, params: models.ProfilesGetAssetParams, *, timeout: float = 30
    ) -> models.ProfilesGetAssetResult:
        return cast(
            models.ProfilesGetAssetResult,
            await self._invoke("profiles.get_asset", params, timeout),
        )

    @overload
    async def list(
        self, params: models.ProfilesListParams, *, timeout: float = 30
    ) -> models.ProfilesListResult: ...
    @overload
    async def list(
        self, params: models.CanonicalProfilesParams, *, timeout: float = 30
    ) -> models.CanonicalProfilesResult: ...
    async def list(
        self,
        params: models.ProfilesListParams | models.CanonicalProfilesParams,
        *,
        timeout: float = 30,
    ) -> models.ProfilesListResult | models.CanonicalProfilesResult:
        return cast(
            models.ProfilesListResult | models.CanonicalProfilesResult,
            await self._invoke("profiles.list", params, timeout),
        )

    async def set_asset(
        self, params: models.ProfilesSetAssetParams, *, timeout: float = 30
    ) -> models.ProfilesSetAssetResult:
        return cast(
            models.ProfilesSetAssetResult,
            await self._invoke("profiles.set_asset", params, timeout),
        )
