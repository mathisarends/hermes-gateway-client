# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._model import IncomingModel, RequestParams


class BotDeliveryListParams(RequestParams):
    profile: str | None = None


class BotDeliveryRow(IncomingModel):
    delivery_id: str
    target: str
    target_handle: str
    state: Annotated[
        Literal["queued", "claimed", "working", "waiting_on_you", "failed"],
        Field(title="BotDeliveryState"),
    ]
    since: float
    preview: str
    waiting_on: str | None = None
    reason: str | None = None
    error: str | None = None


class BotDeliveryState(
    RootModel[Literal["queued", "claimed", "working", "waiting_on_you", "failed"]]
):
    root: Annotated[
        Literal["queued", "claimed", "working", "waiting_on_you", "failed"],
        Field(title="BotDeliveryState"),
    ]


class BotDeliveryListResult(IncomingModel):
    sender: str
    deliveries: Annotated[list[BotDeliveryRow], Field(title="Deliveries")]
