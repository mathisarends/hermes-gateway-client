# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import Field

from hermes_gateway_client._model import IncomingModel, RequestParams


class VerificationEvidenceRow(IncomingModel):
    id: int | None = None
    created_at: str | None = None
    session_id: str | None = None
    cwd: str | None = None
    root: str | None = None
    command: str | None = None
    canonical_command: str | None = None
    kind: str | None = None
    scope: str | None = None
    status: str | None = None
    exit_code: int | None = None
    output_summary: str | None = None


class VerificationStatusInfo(IncomingModel):
    status: str
    evidence: VerificationEvidenceRow | None = None
    root: str | None = None
    session_id: str | None = None
    changed_paths: Annotated[list[str] | None, Field(title="Changed Paths")] = None


class VerificationStatusParams(RequestParams):
    profile: str | None = None
    session_id: str | None = None
    session_key: str | None = None
    cwd: str | None = None


class VerificationStatusResult(IncomingModel):
    verification: VerificationStatusInfo
