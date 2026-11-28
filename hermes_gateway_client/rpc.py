"""Execute gateway methods using the schema of the negotiated dialect."""

from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from enum import StrEnum
from typing import Any, Generic, TypeVar

from pydantic import MISSING, BaseModel

from .errors import METHOD_NOT_FOUND, GatewayRPCError
from .validation import RequestParams, encode_model, incoming

Result = TypeVar("Result", bound=BaseModel)
Other = TypeVar("Other", bound=BaseModel)
Frame = dict[str, Any]
SendRequest = Callable[[str, Any, float], Awaitable[Frame]]


class Dialect(StrEnum):
    """The method schemas a gateway speaks, chosen by its ready event."""

    LEGACY = "legacy"
    CANONICAL = "canonical"


@dataclass(frozen=True)
class Contract(Generic[Result]):
    """The request and result schema of one method in one dialect."""

    params: type[RequestParams]
    result: type[Result]


class RpcExecutor:
    """Validates request fields, sends them and validates the result."""

    def __init__(self, send: SendRequest, dialect: Dialect) -> None:
        self._send = send
        self._dialect = dialect

    async def call(
        self, method: str, contract: Contract[Result], timeout: float, /, **fields: Any
    ) -> Result:
        """Call a method whose schema is the same in every dialect."""
        supplied = {key: value for key, value in fields.items() if value is not MISSING}
        params = contract.params.model_validate(
            supplied, extra="forbid", strict=True, by_name=True
        )
        wire = encode_model(contract.params, params)
        frame = await self._send(method, wire, timeout)
        return incoming(contract.result, frame["result"], frame)

    async def call_canonical(
        self, method: str, contract: Contract[Result], timeout: float, /, **fields: Any
    ) -> Result:
        """Call a method that only a canonical gateway provides."""
        if self._dialect is not Dialect.CANONICAL:
            message = f"{method} is unavailable in this dialect"
            raise GatewayRPCError(METHOD_NOT_FOUND, message)
        return await self.call(method, contract, timeout, **fields)

    async def call_negotiated(
        self,
        method: str,
        legacy: Contract[Result],
        canonical: Contract[Other],
        timeout: float,
        /,
        **fields: Any,
    ) -> Result | Other:
        """Call a method whose schema depends on the negotiated dialect."""
        if self._dialect is Dialect.CANONICAL:
            return await self.call(method, canonical, timeout, **fields)
        return await self.call(method, legacy, timeout, **fields)
