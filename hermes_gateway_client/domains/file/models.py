# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from pydantic import BaseModel, ConfigDict

from hermes_gateway_client._model import IncomingModel, RequestParams


class FileAttachResult(IncomingModel):
    attached: bool
    name: str
    path: str
    ref_path: str
    ref_text: str
    uploaded: bool


class StagedFileUpload(BaseModel):
    model_config = ConfigDict(extra="forbid")
    install_id: str
    path: str
    profile_home: str


class FileAttachParams(RequestParams):
    session_id: str
    profile: str | None = None
    path: str | None = None
    data_url: str | None = None
    name: str | None = None
    staged_upload: StagedFileUpload | None = None
