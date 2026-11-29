"""Call gateway methods using the schema of the negotiated dialect."""

from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from enum import StrEnum
from typing import Any, Generic, Protocol, TypeVar

from pydantic import MISSING, BaseModel

from .errors import METHOD_NOT_FOUND, GatewayRPCError
from .validation import RequestParams, encode_model, incoming

Result = TypeVar("Result", bound=BaseModel)
Result_co = TypeVar("Result_co", bound=BaseModel, covariant=True)
Other_co = TypeVar("Other_co", bound=BaseModel, covariant=True)
Frame = dict[str, Any]
SendRequest = Callable[[str, Any, float], Awaitable[Frame]]


class Dialect(StrEnum):
    """The method schemas a gateway speaks, chosen by its ready event."""

    LEGACY = "legacy"
    CANONICAL = "canonical"


@dataclass(frozen=True)
class Schema(Generic[Result_co]):
    """The request and result model of a method, as such valid in every dialect."""

    params: type[RequestParams]
    result: type[Result_co]

    def resolve(self, _dialect: Dialect) -> "Schema[Result_co]":
        """Return this schema, whatever the dialect."""
        return self


class Contract(Protocol[Result_co]):
    """What a method accepts and returns in each dialect."""

    def resolve(self, _dialect: Dialect, /) -> Schema[Result_co] | None:
        """Return the method's schema, or None in a dialect that lacks the method."""
        ...


@dataclass(frozen=True)
class CanonicalOnly(Generic[Result_co]):
    """A method that only a canonical gateway provides."""

    schema: Schema[Result_co]

    def resolve(self, dialect: Dialect) -> Schema[Result_co] | None:
        """Return the schema unless the gateway is a legacy one."""
        return self.schema if dialect is Dialect.CANONICAL else None


@dataclass(frozen=True, kw_only=True)
class PerDialect(Generic[Result_co, Other_co]):
    """A method whose schema depends on the dialect."""

    legacy: Schema[Result_co]
    canonical: Schema[Other_co]

    def resolve(self, dialect: Dialect) -> Schema[Result_co | Other_co]:
        """Return the schema of the dialect."""
        return self.canonical if dialect is Dialect.CANONICAL else self.legacy


class RpcCaller:
    """Validates request fields, sends them and validates the result."""

    def __init__(self, send: SendRequest, dialect: Dialect) -> None:
        self._send = send
        self._dialect = dialect

    async def __call__(
        self, method: str, contract: Contract[Result], timeout: float, /, **fields: Any
    ) -> Result:
        """Call a method as the negotiated dialect defines it."""
        schema = contract.resolve(self._dialect)
        if schema is None:
            message = f"{method} is unavailable in this dialect"
            raise GatewayRPCError(METHOD_NOT_FOUND, message)
        supplied = {key: value for key, value in fields.items() if value is not MISSING}
        params = schema.params.model_validate(
            supplied, extra="forbid", strict=True, by_name=True
        )
        wire = encode_model(schema.params, params)
        frame = await self._send(method, wire, timeout)
        return incoming(schema.result, frame["result"], frame)
