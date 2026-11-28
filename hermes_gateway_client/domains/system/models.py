# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import Field, RootModel

from hermes_gateway_client._model import IncomingModel, RequestParams


class BatteryCategory(RootModel[Literal["good", "warn", "bad", "critical", "dim"]]):
    root: Annotated[
        Literal["good", "warn", "bad", "critical", "dim"],
        Field(
            description="``agent/battery.py::battery_category`` colour bucket.",
            title="BatteryCategory",
        ),
    ]


class SystemBatteryParams(RequestParams):
    profile: str | None = None


class SystemBatteryResult(IncomingModel):
    available: bool
    percent: int | None = None
    plugged: bool | None = None
    category: Annotated[
        Literal["good", "warn", "bad", "critical", "dim"],
        Field(
            description="``agent/battery.py::battery_category`` colour bucket.",
            title="BatteryCategory",
        ),
    ] = "dim"
