"""The gateway client: handshake, typed methods, events and sessions."""

import asyncio
from collections.abc import AsyncGenerator, AsyncIterator, Awaitable, Callable
from contextlib import asynccontextmanager
from typing import Any, Self, cast

from pydantic import TypeAdapter, ValidationError

from .channel import Channel, Frame, UnhandledRequestError, decode, event_params
from .domains.approval.models import ApprovalRequestParams
from .domains.clarify.models import ClarifyRequestParams
from .domains.client.models import ClientCapabilitiesResult
from .domains.gateway.models import GatewayReadyPayload
from .domains.models import CanonicalClientIdentity
from .errors import GatewayConnectError, GatewayDisconnectedError, GatewayProtocolError
from .events import (
    SERVER_REQUESTS,
    EventType,
    GatewayEvent,
    ServerHandlers,
    ServerRequestType,
)
from .facade import GatewayFacade
from .routing import TurnRouter
from .rpc import Dialect, RpcExecutor
from .sessions import Sessions
from .transport import Connection, Transport, WebSocketTransport
from .validation import encode_model, incoming

_SUBPROTOCOL = "hermes-gateway-v1"
ConnectionProvider = Callable[[], Awaitable[Connection]]
RawEventHandler = Callable[[Frame], Awaitable[None]]
ErrorHandler = Callable[[Exception], None]
TransportFactory = Callable[[Connection], Awaitable[Transport]]
_Handler = Callable[..., Awaitable[Any]]
_EVENT = TypeAdapter[GatewayEvent](GatewayEvent)
_KNOWN_EVENTS = frozenset(EventType)
# Requests an open turn answers itself, without a registered handler.
_TURN_REQUESTS = frozenset({ServerRequestType.APPROVAL, ServerRequestType.CLARIFY})


def _report_error(exc: Exception) -> None:
    """Report a background failure through the event loop's exception handler."""
    asyncio.get_running_loop().call_exception_handler(
        {"message": "Hermes gateway error", "exception": exc}
    )


def _ready(frame: Frame) -> GatewayReadyPayload:
    params = event_params(frame)
    if params["type"] != EventType.GATEWAY_READY:
        message = "Expected gateway.ready as first frame"
        raise GatewayProtocolError(message, frame)
    return incoming(GatewayReadyPayload, params.get("payload"), frame)


def _require_subprotocol(transport: Transport) -> None:
    if transport.subprotocol != _SUBPROTOCOL:
        message = f"Gateway did not negotiate {_SUBPROTOCOL}"
        raise GatewayConnectError(message)


class HermesGatewayClient(GatewayFacade):
    """One gateway connection. Create it with connect()."""

    capabilities: ClientCapabilitiesResult

    def __init__(
        self,
        transport: Transport,
        ready: GatewayReadyPayload,
        *,
        handlers: ServerHandlers | None,
        on_event: RawEventHandler | None,
        on_error: ErrorHandler,
        queue_size: int,
    ) -> None:
        self.ready = ready
        self.dialect = Dialect.CANONICAL if ready.session_authority else Dialect.LEGACY
        self._handlers = cast(
            "dict[str, _Handler]", {} if handlers is None else dict(handlers)
        )
        self._raw = on_event
        self._streams: set[asyncio.Queue[GatewayEvent]] = set()
        self._queue_size = queue_size
        self._channel = Channel(
            transport,
            on_event=self._event,
            on_request=self._server_request,
            on_error=on_error,
            queue_size=queue_size,
        )
        super().__init__(RpcExecutor(self._channel.request, self.dialect))
        self._router = TurnRouter(self, self.dialect, self._channel.closed, queue_size)
        self.sessions = Sessions(self, self._router, self.dialect)

    @classmethod
    @asynccontextmanager
    async def connect(
        cls,
        connection: Connection | ConnectionProvider,
        *,
        handlers: ServerHandlers | None = None,
        on_event: RawEventHandler | None = None,
        identity: CanonicalClientIdentity | None = None,
        on_error: ErrorHandler = _report_error,
        transport_factory: TransportFactory = WebSocketTransport.open,
        connect_timeout: float = 15,
        queue_size: int = 256,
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
                    client = cls(
                        transport,
                        _ready(frame),
                        handlers=handlers,
                        on_event=on_event,
                        on_error=on_error,
                        queue_size=queue_size,
                    )
                    await client._handshake(frame, identity)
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

    async def call(self, method: str, params: Any, *, timeout: float = 30) -> Any:
        """Raw JSON escape hatch for plugin and out-of-contract methods."""
        frame = await self._channel.request(method, params, timeout)
        return frame["result"]

    async def events(self) -> AsyncIterator[GatewayEvent]:
        """Yield discriminated envelopes of known events from the start of iteration."""
        channel = self._channel
        queue: asyncio.Queue[GatewayEvent] = asyncio.Queue(self._queue_size)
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

    async def _handshake(
        self, ready: Frame, identity: CanonicalClientIdentity | None
    ) -> None:
        self._channel.start(ready, heartbeat=bool(self.ready.heartbeat))
        self.capabilities = await self.client.capabilities(server_requests=True)
        if identity is not None:
            await self.client.capabilities(client=identity)

    async def _event(self, frame: Frame) -> None:
        params = event_params(frame)
        if self._raw:
            try:
                await self._raw(params)
            except Exception as exc:  # noqa: BLE001 -- an application callback may fail in any way
                self._channel.report(exc)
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
            self._channel.report(error)
            await self._router.dispatch(params, error)

    async def _server_request(self, frame: Frame) -> Any:
        method = frame["method"]
        handler = self._handlers.get(method)
        if method not in SERVER_REQUESTS or (
            handler is None and method not in _TURN_REQUESTS
        ):
            raise UnhandledRequestError(method)
        params_model, result_model = SERVER_REQUESTS[method]
        params = incoming(params_model, frame.get("params", {}), frame)
        if isinstance(
            params, (ApprovalRequestParams, ClarifyRequestParams)
        ) and self._router.has_turn(params.session_id):
            answer = await self._router.serve(params)
            return encode_model(result_model, answer)
        if handler is None:
            raise UnhandledRequestError(method)
        result = await handler(params)
        return encode_model(result_model, result)
