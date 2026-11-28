# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field


class NotificationClearPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    key: Annotated[str, Field(title="Key")]


class NotificationShowPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    text: Annotated[str, Field(title="Text")]
    level: Annotated[str, Field(title="Level")]
    kind: Annotated[str, Field(title="Kind")]
    ttl_ms: Annotated[int | None, Field(title="Ttl Ms")] = None
    key: Annotated[str | None, Field(title="Key")] = None
    id: Annotated[str | None, Field(title="Id")] = None
    detail: Annotated[str | None, Field(title="Detail")] = None
