"""The gateway client: handshake, typed methods, events and sessions."""

import asyncio
from collections.abc import AsyncGenerator, AsyncIterator, Awaitable, Callable
from contextlib import asynccontextmanager
from typing import Any, Self

from pydantic import TypeAdapter, ValidationError

from .channel import (
    EVENT_QUEUE_SIZE,
    Channel,
    Frame,
    UnhandledRequestError,
    decode,
    event_params,
    report_error,
)
from .domains.approval.models import ApprovalRequestParams
from .domains.clarify.models import ClarifyRequestParams
from .domains.client.models import ClientCapabilitiesResult
from .domains.gateway.models import GatewayReadyPayload
from .errors import GatewayConnectError, GatewayDisconnectedError, GatewayProtocolError
from .events import SERVER_REQUESTS, EventType, GatewayEvent, ServerRequestType
from .facade import GatewayFacade
from .routing import TurnRouter
from .rpc import RpcCaller
from .sessions import Sessions
from .transport import Connection, Transport, WebSocketTransport
from .validation import encode_model, incoming

_SUBPROTOCOL = "hermes-gateway-v1"
ConnectionProvider = Callable[[], Awaitable[Connection]]
TransportFactory = Callable[[Connection], Awaitable[Transport]]
_EVENT = TypeAdapter[GatewayEvent](GatewayEvent)
_KNOWN_EVENTS = frozenset(EventType)


def _ready(frame: Frame) -> GatewayReadyPayload:
    params = event_params(frame)
    if params["type"] != EventType.GATEWAY_READY:
        message = "Expected gateway.ready as first frame"
        raise GatewayProtocolError(message, frame)
    ready = incoming(GatewayReadyPayload, params.get("payload"), frame)
    if not ready.session_authority:
        message = (
            "This Hermes host has no session authority. Connect to a gateway, "
            "for example one started with `hermes gateway run`"
        )
        raise GatewayConnectError(message)
    return ready


def _require_subprotocol(transport: Transport) -> None:
    if transport.subprotocol != _SUBPROTOCOL:
        message = f"Gateway did not negotiate {_SUBPROTOCOL}"
        raise GatewayConnectError(message)


class HermesGatewayClient(GatewayFacade):
    """One gateway connection. Create it with connect()."""

    capabilities: ClientCapabilitiesResult

    def __init__(self, transport: Transport, ready: GatewayReadyPayload) -> None:
        self.ready = ready
        self._streams: set[asyncio.Queue[GatewayEvent]] = set()
        self._channel = Channel(
            transport, on_event=self._event, on_request=self._server_request
        )
        super().__init__(RpcCaller(self._channel.request))
        self._router = TurnRouter(self, self._channel.closed, EVENT_QUEUE_SIZE)
        self.sessions = Sessions(self, self._router)

    @classmethod
    @asynccontextmanager
    async def connect(
        cls,
        connection: Connection | ConnectionProvider,
        *,
        transport_factory: TransportFactory = WebSocketTransport.open,
        connect_timeout: float = 15,
    ) -> AsyncGenerator[Self, None]:
        """Open one connection using a ticket or an async provider of fresh tickets."""
        transport = None
        client = None
        try:
            try:
                async with asyncio.timeout(connect_timeout):
                    if isinstance(connection, Connection):
                        transport = await transport_factory(connection)
                    else:
                        transport = await transport_factory(await connection())
                    _require_subprotocol(transport)
                    raw = await transport.recv()
                    frame = decode(raw)
                    client = cls(transport, _ready(frame))
                    await client._handshake(frame)
            except GatewayConnectError:
                raise
            except Exception as exc:
                # Whatever failed, the application sees one connect failure.
                message = "Gateway connection or handshake failed"
                raise GatewayConnectError(message) from exc
            yield client
        finally:
            if client is not None:
                await client._channel.close()
            elif transport is not None:
                await transport.close()

    async def call_untyped(
        self, method: str, params: Any, *, timeout: float = 30
    ) -> Any:
        """Send raw JSON to a plugin method or another one outside the contract."""
        frame = await self._channel.request(method, params, timeout)
        return frame["result"]

    async def events(self) -> AsyncIterator[GatewayEvent]:
        """Yield discriminated envelopes of known events from the start of iteration."""
        channel = self._channel
        queue: asyncio.Queue[GatewayEvent] = asyncio.Queue(EVENT_QUEUE_SIZE)
        self._streams.add(queue)
        closed = asyncio.create_task(channel.closed.wait())
        try:
            while not channel.closed.is_set():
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
            if channel.failure is not None:
                message = "Event stream disconnected"
                raise GatewayDisconnectedError(message) from channel.failure
        finally:
            self._streams.discard(queue)
            if queue.full():
                queue.get_nowait()  # Release an in-progress put to this retired stream.
            closed.cancel()
            await asyncio.gather(closed, return_exceptions=True)

    async def _handshake(self, ready: Frame) -> None:
        self._channel.start(ready, heartbeat=bool(self.ready.heartbeat))
        self.capabilities = await self.client.capabilities(server_requests=True)

    async def _event(self, frame: Frame) -> None:
        params = event_params(frame)
        try:
            event = None
            if params["type"] in _KNOWN_EVENTS:
                event = _EVENT.validate_python(params, strict=True, extra="allow")
            await self._router.dispatch(params, event)
            if event is not None:
                for queue in tuple(self._streams):
                    await queue.put(event)
        except ValidationError as exc:
            error = GatewayProtocolError(f"Invalid {params['type']} event", frame, exc)
            report_error(error)
            await self._router.dispatch(params, error)

    async def _server_request(self, frame: Frame) -> Any:
        method = frame["method"]
        data = frame.get("params", {})
        if method == ServerRequestType.APPROVAL:
            params = incoming(ApprovalRequestParams, data, frame)
        elif method == ServerRequestType.CLARIFY:
            params = incoming(ClarifyRequestParams, data, frame)
        else:
            raise UnhandledRequestError(method)
        _, result_model = SERVER_REQUESTS[method]
        answer = await self._router.serve(params)
        return encode_model(result_model, answer)
