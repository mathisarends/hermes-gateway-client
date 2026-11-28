# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, RootModel

from hermes_gateway_client._compat import MISSING
from hermes_gateway_client.domains.shared.models import (
    AccountOwner,
    ConnectionOperationTarget,
    SessionOwner,
)
from hermes_gateway_client.rpc import RequestParams


class ConnectionActor(RootModel[Literal["user", "backend_watcher", "clock"]]):
    root: Annotated[
        Literal["user", "backend_watcher", "clock"],
        Field(
            description="``tools/connectors/contract.py::Actor``.",
            title="ConnectionActor",
        ),
    ]


class ConnectionAnswerStatus(RootModel[Literal["approved", "skipped"]]):
    root: Annotated[
        Literal["approved", "skipped"],
        Field(
            description="What the card says about one row: ``tools/connectors/mcp.py::apply_answer``.",
            title="ConnectionAnswerStatus",
        ),
    ]


class ConnectionAnswerTarget(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: Annotated[str, Field(title="Name")]
    status: Annotated[
        Literal["approved", "skipped"],
        Field(
            description="What the card says about one row: ``tools/connectors/mcp.py::apply_answer``.",
            title="ConnectionAnswerStatus",
        ),
    ]
    detail: Annotated[str | None, Field(title="Detail")] = None
    env: Annotated[dict[str, str] | None, Field(title="Env")] = None


class ConnectionRespondResult(BaseModel):
    model_config = ConfigDict(extra="allow")
    status: Annotated[Literal["ok"], Field(title="Status")]
    settled: Annotated[bool, Field(title="Settled")]


class ConnectionAnswer(BaseModel):
    model_config = ConfigDict(extra="forbid")
    targets: Annotated[
        list[ConnectionAnswerTarget] | MISSING, Field(title="Targets")
    ] = MISSING
    settled_by: Literal["all_resolved", "continue", "deadline", "interrupt"] | None = (
        None
    )
    said: Annotated[str | None, Field(title="Said")] = None


class ConnectionRespondParams(RequestParams):
    model_config = ConfigDict(extra="forbid")
    profile: Annotated[str | None, Field(title="Profile")] = None
    owner: Annotated[
        SessionOwner | AccountOwner, Field(discriminator="type", title="Owner")
    ]
    op_id: Annotated[str, Field(title="Op Id")]
    result: ConnectionAnswer


class ConnectionUpdatePayload(BaseModel):
    model_config = ConfigDict(extra="allow")
    op_id: Annotated[str, Field(title="Op Id")]
    seq: Annotated[int, Field(title="Seq")]
    deadline_at: Annotated[float, Field(title="Deadline At")]
    settled: Annotated[bool, Field(title="Settled")]
    settled_at: Annotated[float | None, Field(title="Settled At")] = None
    settled_by: Literal["all_resolved", "continue", "deadline", "interrupt"] | None = (
        None
    )
    targets: Annotated[list[ConnectionOperationTarget], Field(title="Targets")]
    owner: Annotated[
        SessionOwner | AccountOwner, Field(discriminator="type", title="Owner")
    ]
    target: Annotated[str | None, Field(title="Target")] = None
    from_: Annotated[
        Literal[
            "pending",
            "initiated",
            "connected",
            "skipped",
            "failed",
            "expired",
            "not_connected",
        ]
        | None,
        Field(alias="from"),
    ] = None
    to: (
        Literal[
            "pending",
            "initiated",
            "connected",
            "skipped",
            "failed",
            "expired",
            "not_connected",
        ]
        | None
    ) = None
    actor: Literal["user", "backend_watcher", "clock"] | None = None
    detail: Annotated[str | None, Field(title="Detail")] = None
