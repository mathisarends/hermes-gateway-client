# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import Field

from hermes_gateway_client._model import IncomingModel, RequestParams
from hermes_gateway_client.domains.models import SkinPayload


class RuntimeDescribeParams(RequestParams):
    pass


class SessionCreateDescriptor(IncomingModel):
    sources: Annotated[list[str], Field(title="Sources")]
    parameters: Annotated[list[str], Field(title="Parameters")]


class RuntimeDescribeResult(IncomingModel):
    instance_id: str
    profile_id: str
    authority_epoch: int
    capabilities: Annotated[list[str], Field(title="Capabilities")]
    session_create: SessionCreateDescriptor
    skin: SkinPayload | None = None
