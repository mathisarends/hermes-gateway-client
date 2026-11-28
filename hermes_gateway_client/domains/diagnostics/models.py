# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from hermes_gateway_client.rpc import RequestParams


class DiagnosticsShareNousParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    error_context: Annotated[str | None, Field(title="Error Context")] = None
    extra_files: Annotated[dict[str, str] | None, Field(title="Extra Files")] = None
    log_lines: Annotated[int | None, Field(title="Log Lines")] = None


class DiagnosticsShareNousResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    ok: Annotated[bool, Field(title="Ok")]
    view_url: Annotated[str | None, Field(title="View Url")] = None
    upload_id: Annotated[str | None, Field(title="Upload Id")] = None
    expires_at: Annotated[str | None, Field(title="Expires At")] = None
    error: Annotated[str | None, Field(title="Error")] = None
