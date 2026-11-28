# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from hermes_gateway_client.rpc import RequestParams


class BatteryCategory(RootModel[Literal["good", "warn", "bad", "critical", "dim"]]):
    root: Annotated[
        Literal["good", "warn", "bad", "critical", "dim"],
        Field(
            description="``agent/battery.py::battery_category`` colour bucket.",
            title="BatteryCategory",
        ),
    ]


class SystemBatteryParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[str | None, Field(title="Profile")] = None


class SystemBatteryResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    available: Annotated[bool, Field(title="Available")]
    percent: Annotated[int | None, Field(title="Percent")] = None
    plugged: Annotated[bool | None, Field(title="Plugged")] = None
    category: Annotated[
        Literal["good", "warn", "bad", "critical", "dim"],
        Field(
            description="``agent/battery.py::battery_category`` colour bucket.",
            title="BatteryCategory",
        ),
    ] = "dim"
