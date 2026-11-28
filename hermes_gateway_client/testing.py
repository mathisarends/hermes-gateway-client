"""A single in-memory gateway connection for testing application code."""

import asyncio
import json
from collections.abc import Callable
from typing import Any

from .channel import Frame
from .events import SERVER_REQUESTS
from .transport import Connection, Transport


class _MemoryTransport:
    def __init__(
        self, subprotocol: str | None, on_frame: Callable[[Frame], None]
    ) -> None:
        self.subprotocol = subprotocol
        self.is_open = True
        self.inbound: asyncio.Queue[str | None] = asyncio.Queue()
        self._on_frame = on_frame

    async def recv(self) -> str:
        frame = await self.inbound.get()
        if frame is None:
            message = "Fake gateway disconnected"
            raise EOFError(message)
        return frame

    async def send(self, frame: str) -> None:
        if not self.is_open:
            message = "Fake gateway disconnected"
            raise EOFError(message)
        self._on_frame(json.loads(frame))

    async def close(self) -> None:
        if self.is_open:
            self.is_open = False
            self.inbound.put_nowait(None)


class FakeGateway:
    """Pass open as transport_factory; receive() observes every client frame."""

    def __init__(
        self,
        *,
        canonical: bool = False,
        heartbeat: bool = False,
        subprotocol: str | None = "hermes-gateway-v1",
        auto_ready: bool = True,
        auto_handshake: bool = True,
        auto_pong: bool = True,
    ) -> None:
        self.connection = Connection(
            "ws://test.invalid/api/ws",
            ["hermes-gateway-v1", "hermes-gateway-ticket.test"],
        )
        self._auto_handshake = auto_handshake
        self._auto_pong = auto_pong
        self._outbound: asyncio.Queue[Frame] = asyncio.Queue()
        self._transport = _MemoryTransport(subprotocol, self._sent)
        self._used = False
        if auto_ready:
            self.event(
                "gateway.ready",
                {
                    "skin": {},
                    "change_events": True,
                    "replay_epoch": "test",
                    "session_authority": canonical,
                    "heartbeat": heartbeat,
                },
            )

    @property
    def is_open(self) -> bool:
        """Whether the client's connection to this gateway is open."""
        return self._transport.is_open

    async def open(self, _connection: Connection) -> Transport:
        """Hand out the single connection of this gateway."""
        if self._used:
            message = "Use a fresh FakeGateway for each connection"
            raise RuntimeError(message)
        self._used = True
        return self._transport

    async def receive(self) -> Frame:
        """Wait for the next frame the client sent."""
        return await self._outbound.get()

    def send(self, frame: Frame) -> None:
        """Send a JSON-RPC frame to the client."""
        self._transport.inbound.put_nowait(json.dumps({"jsonrpc": "2.0", **frame}))

    def event(self, name: str, payload: Any, **metadata: Any) -> None:
        """Send an event envelope, with session metadata as keywords."""
        self.send(
            {
                "method": "event",
                "params": {"type": name, "payload": payload, **metadata},
            }
        )

    def request(self, ident: str, method: str, params: Frame) -> None:
        """Send a server request the client must answer."""
        self.send({"id": ident, "method": method, "params": params})

    def respond(self, ident: str | int, result: Any) -> None:
        """Answer a request the client sent."""
        self.send({"id": ident, "result": result})

    async def disconnect(self) -> None:
        """Close the connection from the gateway's side."""
        await self._transport.close()

    def _sent(self, message: Frame) -> None:
        self._outbound.put_nowait(message)
        method = message.get("method")
        if method == "client.capabilities" and self._auto_handshake:
            self.respond(message["id"], {"server_requests": sorted(SERVER_REQUESTS)})
        elif method == "gateway.ping" and self._auto_pong:
            self.respond(message["id"], {"pong": True})
