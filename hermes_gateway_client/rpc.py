"""Execute gateway methods using the negotiated dialect's contract."""

from collections.abc import Awaitable, Callable, Mapping
from dataclasses import dataclass
from typing import Any, TypeVar, overload

from pydantic import BaseModel, ValidationError

from ._compat import MISSING
from ._model import RequestParams
from .errors import GatewayProtocolError, GatewayRPCError

Result = TypeVar("Result", bound=BaseModel)
Other = TypeVar("Other", bound=BaseModel)
Frame = dict[str, Any]


MethodModels = tuple[type[RequestParams], type[BaseModel]]


@dataclass(frozen=True)
class RpcReply:
    model: type[BaseModel]
    frame: Frame


class RpcExecutor:
    def __init__(
        self,
        request: Callable[[str, Any, float], Awaitable[Frame]],
        methods: Mapping[str, MethodModels],
    ):
        self._request = request
        self._methods = methods

    def _models_for(self, method: str) -> MethodModels:
        try:
            return self._methods[method]
        except KeyError:
            raise GatewayRPCError(
                -32601, f"{method} is unavailable in this dialect"
            ) from None

    def params_type(self, method: str) -> type[RequestParams]:
        """Resolve the request model for a method with dialect-specific fields."""
        params, _ = self._models_for(method)
        return params

    async def call(self, method: str, timeout: float, /, **fields: Any) -> RpcReply:
        """Validate the supplied fields against the negotiated request schema."""
        model = self.params_type(method)
        supplied = {key: value for key, value in fields.items() if value is not MISSING}
        params = model.model_validate(
            supplied, extra="forbid", strict=True, by_name=True
        )
        return await self.execute(method=method, params=params, timeout=timeout)

    async def execute(
        self, *, method: str, params: RequestParams, timeout: float
    ) -> RpcReply:
        params_model, result_model = self._models_for(method)
        wire = encode_model(params_model, params)
        return RpcReply(result_model, await self._request(method, wire, timeout))


def encode_model(model: type[BaseModel], value: BaseModel) -> Any:
    if not isinstance(value, model):
        raise TypeError(f"Expected {model.__name__}, got {type(value).__name__}")
    data = value.model_dump(mode="json", by_alias=True, exclude_unset=True)
    # Nested model instances may have been constructed with permissive validation.
    return model.model_validate(data, extra="forbid", strict=True).model_dump(
        mode="json", by_alias=True, exclude_unset=True
    )


def incoming(model: type[Result], value: Any, frame: Frame) -> Result:
    try:
        return model.model_validate(value, extra="allow", strict=True)
    except ValidationError as exc:
        raise GatewayProtocolError(f"Invalid {model.__name__}", frame, exc) from exc


@overload
def decode_result(expected: type[Result], reply: RpcReply) -> Result: ...
@overload
def decode_result(
    expected: tuple[type[Result], type[Other]], reply: RpcReply
) -> Result | Other: ...
def decode_result(
    expected: type[Result] | tuple[type[Result], type[Other]], reply: RpcReply
) -> Result | Other:
    if not issubclass(reply.model, expected):
        raise GatewayProtocolError(
            f"Unexpected result model {reply.model.__name__}", reply.frame
        )
    return incoming(reply.model, reply.frame["result"], reply.frame)
