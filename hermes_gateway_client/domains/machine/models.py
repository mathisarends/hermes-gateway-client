# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Literal

from hermes_gateway_client._model import IncomingModel, RequestParams


class MachineInfo(IncomingModel):
    os_family: str | None = None
    os_release: str | None = None
    native_arch: str | None = None
    cpu_model: str | None = None
    ram_gb: int | None = None
    gpu_class: str | None = None
    vendor: str | None = None
    wsl: bool | None = None
    container: bool | None = None


class Params(RequestParams):
    pass


class MachineFactsResult(IncomingModel):
    machine: MachineInfo
    machine_kind: str
    has_nvidia_gpu: bool
    nvidia_platform: Literal["rtx_spark", "dgx_spark", "discrete"] | None = None
    locale: str | None = None
