"""Typed invocation shared by the generated gateway namespaces."""

from collections.abc import Awaitable, Callable
from typing import TypeVar, overload

from pydantic import BaseModel

Invoke = Callable[[str, BaseModel | None, float], Awaitable[BaseModel]]
Result = TypeVar("Result", bound=BaseModel)
Other = TypeVar("Other", bound=BaseModel)


class RpcNamespace:
    def __init__(self, invoke: Invoke) -> None:
        self._invoke = invoke

    @overload
    async def _call(
        self,
        method: str,
        params: BaseModel | None,
        expected: type[Result],
        *,
        timeout: float,
    ) -> Result: ...
    @overload
    async def _call(
        self,
        method: str,
        params: BaseModel | None,
        expected: tuple[type[Result], type[Other]],
        *,
        timeout: float,
    ) -> Result | Other: ...
    async def _call(
        self,
        method: str,
        params: BaseModel | None,
        expected: type[Result] | tuple[type[Result], type[Other]],
        *,
        timeout: float,
    ) -> Result | Other:
        result = await self._invoke(method, params, timeout)
        if not isinstance(result, expected):
            raise TypeError(
                f"{method} returned an unexpected model: {type(result).__name__}"
            )
        return result
