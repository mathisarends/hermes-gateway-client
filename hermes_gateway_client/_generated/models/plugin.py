# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from ._missing import MISSING


class PluginCardDirectivePayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    name: Annotated[str, Field(title="Name")]
    attrs: Annotated[dict[str, str] | MISSING, Field(title="Attrs")] = MISSING


class PluginCardPayload(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    plugin_id: Annotated[str, Field(title="Plugin Id")]
    card_id: Annotated[str, Field(title="Card Id")]
    text: Annotated[str, Field(title="Text")]
    directive: PluginCardDirectivePayload | None = None
