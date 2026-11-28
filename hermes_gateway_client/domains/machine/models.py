# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.rpc import RequestParams


class MachineInfo(BaseModel):
    model_config = ConfigDict(extra="allow")
    os_family: Annotated[str | None, Field(title="Os Family")] = None
    os_release: Annotated[str | None, Field(title="Os Release")] = None
    native_arch: Annotated[str | None, Field(title="Native Arch")] = None
    cpu_model: Annotated[str | None, Field(title="Cpu Model")] = None
    ram_gb: Annotated[int | None, Field(title="Ram Gb")] = None
    gpu_class: Annotated[str | None, Field(title="Gpu Class")] = None
    vendor: Annotated[str | None, Field(title="Vendor")] = None
    wsl: Annotated[bool | None, Field(title="Wsl")] = None
    container: Annotated[bool | None, Field(title="Container")] = None


class Params(RequestParams):
    model_config = ConfigDict(extra="forbid")


class MachineFactsResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    machine: MachineInfo
    machine_kind: Annotated[str, Field(title="Machine Kind")]
    has_nvidia_gpu: Annotated[bool, Field(title="Has Nvidia Gpu")]
    nvidia_platform: Annotated[
        Literal["rtx_spark", "dgx_spark", "discrete"] | None,
        Field(title="Nvidia Platform"),
    ] = None
    locale: Annotated[str | None, Field(title="Locale")] = None
