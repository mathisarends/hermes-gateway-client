# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.rpc import RequestParams


class FileAttachResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    attached: Annotated[bool, Field(title="Attached")]
    name: Annotated[str, Field(title="Name")]
    path: Annotated[str, Field(title="Path")]
    ref_path: Annotated[str, Field(title="Ref Path")]
    ref_text: Annotated[str, Field(title="Ref Text")]
    uploaded: Annotated[bool, Field(title="Uploaded")]


class StagedFileUpload(BaseModel):
    model_config = ConfigDict(extra="forbid")
    install_id: Annotated[str, Field(title="Install Id")]
    path: Annotated[str, Field(title="Path")]
    profile_home: Annotated[str, Field(title="Profile Home")]


class FileAttachParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    session_id: Annotated[str, Field(title="Session Id")]
    profile: Annotated[str | None, Field(title="Profile")] = None
    path: Annotated[str | None, Field(title="Path")] = None
    data_url: Annotated[str | None, Field(title="Data Url")] = None
    name: Annotated[str | None, Field(title="Name")] = None
    staged_upload: StagedFileUpload | None = None
