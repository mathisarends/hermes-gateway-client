# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from collections.abc import Awaitable, Callable

from pydantic import BaseModel

Invoke = Callable[[str, BaseModel, float], Awaitable[BaseModel]]


class Namespace:
    def __init__(self, invoke: Invoke) -> None:
        self._invoke = invoke
