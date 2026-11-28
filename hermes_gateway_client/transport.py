"""Text-frame transports. One instance represents one connection."""

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import Protocol

from websockets.asyncio.client import ClientConnection, connect
from websockets.protocol import State
from websockets.typing import Subprotocol

from .errors import GatewayProtocolError


@dataclass(frozen=True)
class Connection:
    url: str
    protocols: Sequence[str] = field(repr=False)


class Transport(Protocol):
    @property
    def subprotocol(self) -> str | None: ...
    @property
    def is_open(self) -> bool: ...
    async def send(self, frame: str) -> None: ...
    async def recv(self) -> str: ...
    async def close(self) -> None: ...


class WebSocketTransport:
    def __init__(self, socket: ClientConnection):
        self._socket = socket

    @classmethod
    async def open(cls, connection: Connection) -> "WebSocketTransport":
        socket = await connect(
            connection.url,
            subprotocols=[Subprotocol(p) for p in connection.protocols],
            ping_interval=None,
            open_timeout=None,
            max_size=8 * 1024 * 1024,
        )
        return cls(socket)

    @property
    def subprotocol(self) -> str | None:
        return self._socket.subprotocol

    @property
    def is_open(self) -> bool:
        return self._socket.state is State.OPEN

    async def send(self, frame: str) -> None:
        await self._socket.send(frame)

    async def recv(self) -> str:
        frame = await self._socket.recv()
        if not isinstance(frame, str):
            raise GatewayProtocolError("Expected a text frame", frame)
        return frame

    async def close(self) -> None:
        await self._socket.close()
