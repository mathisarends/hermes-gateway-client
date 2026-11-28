# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608

from hermes_gateway_client.models import ProjectFactsParams, ProjectFactsResult
from hermes_gateway_client.rpc import RpcNamespace


class ProjectAPI(RpcNamespace):
    async def facts(
        self, params: ProjectFactsParams | None = None, *, timeout: float = 30
    ) -> ProjectFactsResult:
        """Structured project facts for a cwd so UIs don't re-sniff the workspace."""
        return await self._call(
            "project.facts", params, ProjectFactsResult, timeout=timeout
        )
