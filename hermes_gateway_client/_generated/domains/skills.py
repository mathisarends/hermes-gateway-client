# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import (
    SkillsManageParams,
    SkillsManageResult,
    SkillsReloadParams,
    SkillsReloadResult,
)
from hermes_gateway_client.rpc import RpcNamespace


class SkillsAPI(RpcNamespace):
    async def manage(
        self, params: SkillsManageParams | None = None, *, timeout: float = 30
    ) -> SkillsManageResult:
        """Skills hub backend: list the profile's skills or search / browse /
        inspect / install from the hub."""
        return await self._call(
            "skills.manage", params, SkillsManageResult, timeout=timeout
        )

    async def reload(
        self, params: SkillsReloadParams | None = None, *, timeout: float = 30
    ) -> SkillsReloadResult:
        """Re-scan skill dirs; the pre-rendered ``output`` is what /reload-skills
        prints."""
        return await self._call(
            "skills.reload", params, SkillsReloadResult, timeout=timeout
        )
