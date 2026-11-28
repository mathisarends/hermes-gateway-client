# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

import builtins
from enum import StrEnum
from typing import Any

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.rpc import RpcExecutor, decode_result

from .models import (
    CanonicalProfilesResult,
    ProfileNameParams,
    ProfilesConfigureParams,
    ProfilesConfigureResult,
    ProfilesCreateParams,
    ProfilesCreateResult,
    ProfilesDescribeResult,
    ProfilesGetAssetParams,
    ProfilesGetAssetResult,
    ProfilesListResult,
    ProfilesSetAssetParams,
    ProfilesSetAssetResult,
)


class ProfilesCommand(StrEnum):
    CONFIGURE = "profiles.configure"
    CREATE = "profiles.create"
    DESCRIBE = "profiles.describe"
    GET_ASSET = "profiles.get_asset"
    LIST = "profiles.list"
    SET_ASSET = "profiles.set_asset"


class ProfilesApi:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor

    async def configure(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        name: str | None | MISSING = MISSING,
        ui_meta: dict[str, Any] | None | MISSING = MISSING,
        ui_meta_expected_revisions: dict[str, int] | None | MISSING = MISSING,
        soul: str | None | MISSING = MISSING,
        description: str | None | MISSING = MISSING,
        model: str | None | MISSING = MISSING,
        provider: str | None | MISSING = MISSING,
        confirm_expensive_model: bool | str | None | MISSING = MISSING,
        disabled_skills: builtins.list[str] | None | MISSING = MISSING,
        enabled_toolsets: builtins.list[str] | None | MISSING = MISSING,
        enabled_mcp_servers: builtins.list[str] | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProfilesConfigureResult:
        """Editor Save: apply any subset of a profile's sections and report each
        one."""
        rpc_reply = await self._executor.execute(
            method=ProfilesCommand.CONFIGURE,
            params=ProfilesConfigureParams.from_fields(
                profile=profile,
                name=name,
                ui_meta=ui_meta,
                ui_meta_expected_revisions=ui_meta_expected_revisions,
                soul=soul,
                description=description,
                model=model,
                provider=provider,
                confirm_expensive_model=confirm_expensive_model,
                disabled_skills=disabled_skills,
                enabled_toolsets=enabled_toolsets,
                enabled_mcp_servers=enabled_mcp_servers,
            ),
            timeout=timeout,
        )
        return decode_result(ProfilesConfigureResult, rpc_reply)

    async def create(
        self,
        *,
        name: str,
        profile: str | None | MISSING = MISSING,
        description: str | None | MISSING = MISSING,
        clone_from: str | None | MISSING = MISSING,
        clone_all: bool | str | None | MISSING = MISSING,
        clone_channels: bool | str | None | MISSING = MISSING,
        no_skills: bool | str | None | MISSING = MISSING,
        no_alias: bool | str | None | MISSING = MISSING,
        soul: str | None | MISSING = MISSING,
        model: str | None | MISSING = MISSING,
        provider: str | None | MISSING = MISSING,
        share_auth: bool | str | None | MISSING = MISSING,
        mirror_credentials: bool | str | None | MISSING = MISSING,
        clone_config: bool | str | None | MISSING = MISSING,
        sync_imports: bool | str | None | MISSING = MISSING,
        report: bool | str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProfilesCreateResult:
        """Create a profile (ws twin of POST /api/profiles), mirroring launch
        credentials by default."""
        rpc_reply = await self._executor.execute(
            method=ProfilesCommand.CREATE,
            params=ProfilesCreateParams.from_fields(
                name=name,
                profile=profile,
                description=description,
                clone_from=clone_from,
                clone_all=clone_all,
                clone_channels=clone_channels,
                no_skills=no_skills,
                no_alias=no_alias,
                soul=soul,
                model=model,
                provider=provider,
                share_auth=share_auth,
                mirror_credentials=mirror_credentials,
                clone_config=clone_config,
                sync_imports=sync_imports,
                report=report,
            ),
            timeout=timeout,
        )
        return decode_result(ProfilesCreateResult, rpc_reply)

    async def describe(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        name: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProfilesDescribeResult:
        """Everything the profile editor shows: soul, model pin, skills, toolsets,
        MCP servers."""
        rpc_reply = await self._executor.execute(
            method=ProfilesCommand.DESCRIBE,
            params=ProfileNameParams.from_fields(profile=profile, name=name),
            timeout=timeout,
        )
        return decode_result(ProfilesDescribeResult, rpc_reply)

    async def get_asset(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        name: str | None | MISSING = MISSING,
        asset: str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProfilesGetAssetResult:
        """A profile asset as a data URL."""
        rpc_reply = await self._executor.execute(
            method=ProfilesCommand.GET_ASSET,
            params=ProfilesGetAssetParams.from_fields(
                profile=profile, name=name, asset=asset
            ),
            timeout=timeout,
        )
        return decode_result(ProfilesGetAssetResult, rpc_reply)

    async def list(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        include_sessions: bool | str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProfilesListResult | CanonicalProfilesResult:
        """Roster of profiles with previews so a client paints without N follow-up
        calls."""
        params_type = self._executor.params_type(ProfilesCommand.LIST)
        rpc_reply = await self._executor.execute(
            method=ProfilesCommand.LIST,
            params=params_type.from_fields(
                profile=profile, include_sessions=include_sessions
            ),
            timeout=timeout,
        )
        return decode_result((ProfilesListResult, CanonicalProfilesResult), rpc_reply)

    async def set_asset(
        self,
        *,
        profile: str | None | MISSING = MISSING,
        name: str | None | MISSING = MISSING,
        asset: str | None | MISSING = MISSING,
        data: str | None | MISSING = MISSING,
        clear: bool | str | None | MISSING = MISSING,
        timeout: float = 30,
    ) -> ProfilesSetAssetResult:
        """Store or clear a profile asset (avatar) atomically."""
        rpc_reply = await self._executor.execute(
            method=ProfilesCommand.SET_ASSET,
            params=ProfilesSetAssetParams.from_fields(
                profile=profile, name=name, asset=asset, data=data, clear=clear
            ),
            timeout=timeout,
        )
        return decode_result(ProfilesSetAssetResult, rpc_reply)
