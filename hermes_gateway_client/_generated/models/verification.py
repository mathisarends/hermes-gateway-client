# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field


class VerificationEvidenceRow(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    id: Annotated[int | None, Field(title="Id")] = None
    created_at: Annotated[str | None, Field(title="Created At")] = None
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    cwd: Annotated[str | None, Field(title="Cwd")] = None
    root: Annotated[str | None, Field(title="Root")] = None
    command: Annotated[str | None, Field(title="Command")] = None
    canonical_command: Annotated[str | None, Field(title="Canonical Command")] = None
    kind: Annotated[str | None, Field(title="Kind")] = None
    scope: Annotated[str | None, Field(title="Scope")] = None
    status: Annotated[str | None, Field(title="Status")] = None
    exit_code: Annotated[int | None, Field(title="Exit Code")] = None
    output_summary: Annotated[str | None, Field(title="Output Summary")] = None


class VerificationStatusInfo(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    status: Annotated[str, Field(title="Status")]
    evidence: VerificationEvidenceRow | None = None
    root: Annotated[str | None, Field(title="Root")] = None
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    changed_paths: Annotated[list[str] | None, Field(title="Changed Paths")] = None


class VerificationStatusParams(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
    )
    profile: Annotated[str | None, Field(title="Profile")] = None
    session_id: Annotated[str | None, Field(title="Session Id")] = None
    session_key: Annotated[str | None, Field(title="Session Key")] = None
    cwd: Annotated[str | None, Field(title="Cwd")] = None


class VerificationStatusResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
    )
    verification: VerificationStatusInfo
