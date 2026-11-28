from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator, Awaitable, Callable
from contextlib import asynccontextmanager
from typing import Any, Literal, cast

from pydantic import TypeAdapter, ValidationError

from .api import GatewayFacade
from .channel import Channel, Frame, UnhandledRequest, decode, event_params
from .errors import GatewayConnectError, GatewayDisconnectedError, GatewayProtocolError
from .events import GatewayEvent, ServerHandlers
from .models import (
    ApprovalRequestParams,
    CanonicalClientIdentity,
    ClarifyRequestParams,
    ClientCapabilitiesResult,
    GatewayReadyPayload,
)
from .registry import CANONICAL_METHODS, CLIENT_METHODS, NOTIFICATIONS, SERVER_REQUESTS
from .rpc import RpcExecutor, encode_model, incoming
from .sessions import Sessions
from .transport import Connection, Transport, WebSocketTransport

Handler = Callable[..., Awaitable[Any]]


def report_error(exc: Exception) -> None:
    asyncio.get_running_loop().call_exception_handler(
        {"message": "Hermes gateway error", "exception": exc}
    )


_EVENT = TypeAdapter[GatewayEvent](GatewayEvent)


class HermesGatewayClient(GatewayFacade):
    sessions: Sessions
    ready: GatewayReadyPayload
    capabilities: ClientCapabilitiesResult
    dialect: Literal["legacy", "canonical"]

    def __init__(
        self,
        transport: Transport,
        *,
        on_error: Callable[[Exception], None],
        queue_size: int,
        dialect: Literal["legacy", "canonical"] = "legacy",
    ):
        self.dialect = dialect
        self._handlers: dict[str, Handler] = {}
        self._raw: Callable[[Frame], Awaitable[None]] | None = None
        self._streams: set[asyncio.Queue[GatewayEvent]] = set()
        self._queue_size = queue_size
        self._channel = Channel(
            transport, self._event, self._server_request, on_error, queue_size
        )

        methods = (
            CLIENT_METHODS | CANONICAL_METHODS
            if dialect == "canonical"
            else CLIENT_METHODS
        )
        super().__init__(RpcExecutor(self._channel.request, methods))

    @classmethod
    @asynccontextmanager
    async def connect(
        cls,
        connection: Connection | Callable[[], Awaitable[Connection]],
        *,
        handlers: ServerHandlers | None = None,
        on_event: Callable[[Frame], Awaitable[None]] | None = None,
        identity: CanonicalClientIdentity | None = None,
        on_error: Callable[[Exception], None] = report_error,
        transport_factory: Callable[
            [Connection], Awaitable[Transport]
        ] = WebSocketTransport.open,
        connect_timeout: float = 15,
        queue_size: int = 256,
    ) -> AsyncIterator[HermesGatewayClient]:
        """Open one connection using a ticket or an async provider of fresh tickets."""
        transport = None
        client = None
        try:
            try:
                async with asyncio.timeout(connect_timeout):
                    descriptor = (
                        await connection() if callable(connection) else connection
                    )
                    transport = await transport_factory(descriptor)
                    if transport.subprotocol != "hermes-gateway-v1":
                        raise GatewayConnectError(
                            "Gateway did not negotiate hermes-gateway-v1"
                        )
                    frame = decode(await transport.recv())
                    params = event_params(frame)
                    if params["type"] != "gateway.ready":
                        raise GatewayProtocolError(
                            "Expected gateway.ready as first frame", frame
                        )
                    ready = incoming(GatewayReadyPayload, params.get("payload"), frame)
                    client = cls(
                        transport,
                        on_error=on_error,
                        queue_size=queue_size,
                        dialect="canonical" if ready.session_authority else "legacy",
                    )
                    client.ready = ready
                    client.sessions = Sessions(
                        client, client.dialect, client._channel.closed, queue_size
                    )
                    client._handlers = dict(cast(dict[str, Handler], handlers or {}))
                    client._raw = on_event
                    client._channel.start(frame, bool(client.ready.heartbeat))
                    client.capabilities = await client.client.capabilities(
                        server_requests=True
                    )
                    if identity is not None:
                        await client.client.capabilities(client=identity)
            except GatewayConnectError:
                raise
            except Exception as exc:
                raise GatewayConnectError(
                    "Gateway connection or handshake failed"
                ) from exc
            yield client
        finally:
            if client is not None:
                await client._channel.close()
            elif transport is not None:
                await transport.close()

    async def call(self, method: str, params: Any, *, timeout: float = 30) -> Any:
        """Raw JSON escape hatch for plugin and out-of-contract methods."""
        return (await self._channel.request(method, params, timeout))["result"]

    async def events(self) -> AsyncIterator[GatewayEvent]:
        """Yield discriminated envelopes of known events from the start of iteration."""
        queue: asyncio.Queue[GatewayEvent] = asyncio.Queue(self._queue_size)
        self._streams.add(queue)
        closed = asyncio.create_task(self._channel.closed.wait())
        try:
            while not self._channel.closed.is_set():
                item = asyncio.create_task(queue.get())
                try:
                    done, _ = await asyncio.wait(
                        (item, closed), return_when=asyncio.FIRST_COMPLETED
                    )
                finally:
                    if not item.done():
                        item.cancel()
                        await asyncio.gather(item, return_exceptions=True)
                if item in done:
                    yield item.result()
            if self._channel.failure is not None:
                raise GatewayDisconnectedError(
                    "Event stream disconnected"
                ) from self._channel.failure
        finally:
            self._streams.discard(queue)
            if queue.full():
                queue.get_nowait()  # Release an in-progress put to this retired stream.
            closed.cancel()
            await asyncio.gather(closed, return_exceptions=True)

    async def _event(self, frame: Frame) -> None:
        params = event_params(frame)
        if self._raw:
            try:
                await self._raw(params)
            except Exception as exc:
                self._channel.report(exc)
        try:
            event = None
            if params["type"] in NOTIFICATIONS:
                event = _EVENT.validate_python(params, strict=True, extra="allow")
            await self.sessions._event(params, event)
            if event is not None:
                for queue in tuple(self._streams):
                    await queue.put(event)
        except ValidationError as exc:
            error = GatewayProtocolError(f"Invalid {params['type']} event", frame, exc)
            self._channel.report(error)
            await self.sessions._event(params, error)

    async def _server_request(self, frame: Frame) -> Any:
        method = frame["method"]
        handler = self._handlers.get(method)
        if method not in SERVER_REQUESTS or (
            handler is None and method not in ("approval", "clarify")
        ):
            raise UnhandledRequest(method)
        p, r = SERVER_REQUESTS[method]
        params = incoming(p, frame.get("params", {}), frame)
        if (
            isinstance(params, (ApprovalRequestParams, ClarifyRequestParams))
            and params.session_id in self.sessions._active
        ):
            return encode_model(r, await self.sessions._request(params))
        if handler is None:
            raise UnhandledRequest(method)
        return encode_model(r, await handler(params))
