"""Text-frame transports. One instance represents one connection."""

from collections.abc import Sequence
from dataclasses import dataclass, field
from typing import Protocol, Self

from websockets.asyncio.client import ClientConnection, connect
from websockets.protocol import State
from websockets.typing import Subprotocol

from .errors import GatewayProtocolError

_MAX_FRAME_BYTES = 8 * 1024 * 1024


@dataclass(frozen=True)
class Connection:
    """Where to connect and the subprotocols that carry the one-time ticket."""

    url: str
    protocols: Sequence[str] = field(repr=False)


class Transport(Protocol):
    """An open connection that exchanges text frames."""

    @property
    def subprotocol(self) -> str | None:
        """The subprotocol the peer selected."""
        ...

    @property
    def is_open(self) -> bool:
        """Whether frames can still be sent."""
        ...

    async def send(self, frame: str) -> None:
        """Send one text frame."""
        ...

    async def recv(self) -> str:
        """Wait for the next text frame."""
        ...

    async def close(self) -> None:
        """Close the connection."""
        ...


class WebSocketTransport:
    """A transport over a WebSocket; the client sends its own heartbeats."""

    def __init__(self, socket: ClientConnection) -> None:
        self._socket = socket

    @classmethod
    async def open(cls, connection: Connection) -> Self:
        """Connect to the gateway; the caller bounds the time this may take."""
        subprotocols = [Subprotocol(protocol) for protocol in connection.protocols]
        socket = await connect(
            connection.url,
            subprotocols=subprotocols,
            ping_interval=None,
            open_timeout=None,
            max_size=_MAX_FRAME_BYTES,
        )
        return cls(socket)

    @property
    def subprotocol(self) -> str | None:
        """The subprotocol the gateway selected."""
        return self._socket.subprotocol

    @property
    def is_open(self) -> bool:
        """Whether the WebSocket is open."""
        return self._socket.state is State.OPEN

    async def send(self, frame: str) -> None:
        """Send one text frame."""
        await self._socket.send(frame)

    async def recv(self) -> str:
        """Wait for the next frame, which must be text."""
        frame = await self._socket.recv()
        if not isinstance(frame, str):
            message = "Expected a text frame"
            raise GatewayProtocolError(message, frame)
        return frame

    async def close(self) -> None:
        """Close the WebSocket."""
        await self._socket.close()
