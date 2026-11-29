"""Call gateway methods with validated parameters and results."""

from collections.abc import Awaitable, Callable
from typing import Any, TypeVar

from pydantic import MISSING, BaseModel

from .validation import RequestParams, encode_model, incoming

Result = TypeVar("Result", bound=BaseModel)
Frame = dict[str, Any]
SendRequest = Callable[[str, Any, float], Awaitable[Frame]]


class RpcCaller:
    """Validates request fields, sends them and validates the result."""

    def __init__(self, send: SendRequest) -> None:
        self._send = send

    async def __call__(
        self,
        method: str,
        params: type[RequestParams],
        result: type[Result],
        timeout: float,
        /,
        **fields: Any,
    ) -> Result:
        """Call a method with the fields that were supplied."""
        supplied = {key: value for key, value in fields.items() if value is not MISSING}
        request = params.model_validate(
            supplied, extra="forbid", strict=True, by_name=True
        )
        frame = await self._send(method, encode_model(params, request), timeout)
        return incoming(result, frame["result"], frame)
