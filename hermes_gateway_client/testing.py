"""A single in-memory gateway connection for testing application code."""

from __future__ import annotations

import asyncio
import json
from typing import Any

from ._generated.registry import SERVER_REQUESTS
from .channel import Frame
from .transport import Connection, Transport


class _MemoryTransport:
    def __init__(self, gateway: FakeGateway):
        self.gateway = gateway
        self.is_open = True
        self.subprotocol = gateway.subprotocol

    async def recv(self) -> str:
        frame = await self.gateway._inbound.get()
        if frame is None:
            raise EOFError("Fake gateway disconnected")
        return frame

    async def send(self, frame: str) -> None:
        if not self.is_open:
            raise EOFError("Fake gateway disconnected")
        message = json.loads(frame)
        self.gateway._outbound.put_nowait(message)
        if (
            message.get("method") == "client.capabilities"
            and self.gateway.auto_handshake
        ):
            self.gateway.respond(
                message["id"], {"server_requests": sorted(SERVER_REQUESTS)}
            )
        elif message.get("method") == "gateway.ping" and self.gateway.auto_pong:
            self.gateway.respond(message["id"], {"pong": True})

    async def close(self) -> None:
        if self.is_open:
            self.is_open = False
            self.gateway._inbound.put_nowait(None)


class FakeGateway:
    """Pass open as transport_factory. receive() observes every client frame, including handshake."""

    def __init__(
        self,
        *,
        canonical: bool = False,
        heartbeat: bool = False,
        subprotocol: str | None = "hermes-gateway-v1",
        auto_ready: bool = True,
        auto_handshake: bool = True,
        auto_pong: bool = True,
    ):
        self.connection = Connection(
            "ws://test.invalid/api/ws",
            ["hermes-gateway-v1", "hermes-gateway-ticket.test"],
        )
        self.subprotocol = subprotocol
        self.auto_handshake = auto_handshake
        self.auto_pong = auto_pong
        self._inbound: asyncio.Queue[str | None] = asyncio.Queue()
        self._outbound: asyncio.Queue[Frame] = asyncio.Queue()
        self._transport = _MemoryTransport(self)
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

    async def open(self, connection: Connection) -> Transport:
        if self._used:
            raise RuntimeError("Use a fresh FakeGateway for each connection")
        self._used = True
        return self._transport

    async def receive(self) -> Frame:
        return await self._outbound.get()

    def send(self, frame: Frame) -> None:
        self._inbound.put_nowait(json.dumps({"jsonrpc": "2.0", **frame}))

    def event(self, name: str, payload: Any, **metadata: Any) -> None:
        self.send(
            {
                "method": "event",
                "params": {"type": name, "payload": payload, **metadata},
            }
        )

    def request(self, ident: str, method: str, params: Frame) -> None:
        self.send({"id": ident, "method": method, "params": params})

    def respond(self, ident: str | int, result: Any) -> None:
        self.send({"id": ident, "result": result})

    async def disconnect(self) -> None:
        await self._transport.close()
