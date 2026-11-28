# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from hermes_gateway_client.rpc import RequestParams


class BotDeliveryListParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[str | None, Field(title="Profile")] = None


class BotDeliveryRow(BaseModel):
    model_config = ConfigDict(extra="allow")
    delivery_id: Annotated[str, Field(title="Delivery Id")]
    target: Annotated[str, Field(title="Target")]
    target_handle: Annotated[str, Field(title="Target Handle")]
    state: Annotated[
        Literal["queued", "claimed", "working", "waiting_on_you", "failed"],
        Field(title="BotDeliveryState"),
    ]
    since: Annotated[float, Field(title="Since")]
    preview: Annotated[str, Field(title="Preview")]
    waiting_on: Annotated[str | None, Field(title="Waiting On")] = None
    reason: Annotated[str | None, Field(title="Reason")] = None
    error: Annotated[str | None, Field(title="Error")] = None


class BotDeliveryState(
    RootModel[Literal["queued", "claimed", "working", "waiting_on_you", "failed"]]
):
    root: Annotated[
        Literal["queued", "claimed", "working", "waiting_on_you", "failed"],
        Field(title="BotDeliveryState"),
    ]


class BotDeliveryListResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    sender: Annotated[str, Field(title="Sender")]
    deliveries: Annotated[list[BotDeliveryRow], Field(title="Deliveries")]
