from __future__ import annotations

import asyncio
from collections import defaultdict
from collections.abc import AsyncIterator, Awaitable, Callable
from contextlib import asynccontextmanager
from typing import Any, Literal, TypeVar

from pydantic import BaseModel, ValidationError

from ._generated.api import GatewayFacade
from ._generated.events import Subscriptions, Unsubscribe
from ._generated.models import (
    CanonicalClientIdentity,
    ClientCapabilitiesParams,
    ClientCapabilitiesResult,
    GatewayReadyPayload,
)
from ._generated.registry import (
    CANONICAL_METHODS,
    CLIENT_METHODS,
    NOTIFICATIONS,
    SERVER_REQUESTS,
)
from .channel import Channel, Frame, UnhandledRequest, decode, event_params
from .errors import (
    GatewayConnectError,
    GatewayDisconnectedError,
    GatewayProtocolError,
    GatewayRPCError,
)
from .transport import Connection, Transport, WebSocketTransport

Model = TypeVar("Model", bound=BaseModel)
Handler = Callable[..., Awaitable[Any]]


def incoming(model: type[Model], value: Any, frame: Frame) -> Model:
    try:
        return model.model_validate(value, extra="allow", strict=True)
    except ValidationError as exc:
        raise GatewayProtocolError(f"Invalid {model.__name__}", frame, exc) from exc


def outgoing(model: type[BaseModel], value: BaseModel) -> Any:
    if not isinstance(value, model):
        raise TypeError(f"Expected {model.__name__}, got {type(value).__name__}")
    data = value.model_dump(mode="json", by_alias=True, exclude_unset=True)
    return model.model_validate(data, extra="forbid", strict=True).model_dump(
        mode="json", by_alias=True, exclude_unset=True
    )


def report_error(exc: Exception) -> None:
    asyncio.get_running_loop().call_exception_handler(
        {"message": "Hermes gateway error", "exception": exc}
    )


class HermesGatewayClient(GatewayFacade, Subscriptions):
    ready: GatewayReadyPayload
    capabilities: ClientCapabilitiesResult
    dialect: Literal["legacy", "canonical"]

    def __init__(
        self,
        transport: Transport,
        *,
        on_error: Callable[[Exception], None],
        queue_size: int,
    ):
        super().__init__(self._typed_call)
        self._handlers: dict[str, Handler] = {}
        self._listeners: dict[str, list[Handler]] = defaultdict(list)
        self._raw: list[Handler] = []
        self._streams: set[asyncio.Queue[BaseModel]] = set()
        self._queue_size = queue_size
        self._channel = Channel(
            transport, self._event, self._server_request, on_error, queue_size
        )

    @classmethod
    @asynccontextmanager
    async def connect(
        cls,
        connection: Connection,
        *,
        setup: Callable[[HermesGatewayClient], None] | None = None,
        identity: CanonicalClientIdentity | None = None,
        on_error: Callable[[Exception], None] = report_error,
        transport_factory: Callable[
            [Connection], Awaitable[Transport]
        ] = WebSocketTransport.open,
        connect_timeout: float = 15,
        queue_size: int = 256,
    ) -> AsyncIterator[HermesGatewayClient]:
        """Open one ticket-bearing connection. Register server handlers in setup."""
        transport = None
        client = None
        try:
            try:
                async with asyncio.timeout(connect_timeout):
                    transport = await transport_factory(connection)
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
                    client = cls(transport, on_error=on_error, queue_size=queue_size)
                    client.ready = incoming(
                        GatewayReadyPayload, params.get("payload"), frame
                    )
                    client.dialect = (
                        "canonical" if client.ready.session_authority else "legacy"
                    )
                    if setup is not None:
                        setup(client)
                    client._channel.start(frame, bool(client.ready.heartbeat))
                    client.capabilities = await client.client.capabilities(
                        ClientCapabilitiesParams(server_requests=bool(client._handlers))
                    )
                    if identity is not None:
                        await client.client.capabilities(
                            ClientCapabilitiesParams(client=identity)
                        )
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

    async def _typed_call(
        self, method: str, params: BaseModel, timeout: float
    ) -> BaseModel:
        entry = CANONICAL_METHODS.get(method) if self.dialect == "canonical" else None
        if entry is None:
            entry = CLIENT_METHODS.get(method)
        if entry is None:
            raise GatewayRPCError(
                -32601, f"{method} is unavailable in the {self.dialect} dialect"
            )
        p, r = entry
        frame = await self._channel.request(method, outgoing(p, params), timeout)
        return incoming(r, frame["result"], frame)

    def _register(self, kind: str, name: str, handler: Handler) -> Unsubscribe:
        if kind == "on":
            if name not in NOTIFICATIONS:
                raise ValueError(f"Unknown notification {name}")
            return self._listen(self._listeners[name], handler)
        if name not in SERVER_REQUESTS or name in self._handlers:
            raise ValueError(f"Unknown or already handled server request {name}")
        self._handlers[name] = handler
        active = True

        def remove() -> None:
            nonlocal active
            if active:
                self._handlers.pop(name, None)
                active = False

        return remove

    @staticmethod
    def _listen(listeners: list[Handler], handler: Handler) -> Unsubscribe:
        listeners.append(handler)
        active = True

        def remove() -> None:
            nonlocal active
            if active:
                listeners.remove(handler)
                active = False

        return remove

    def on_any(self, handler: Callable[[Frame], Awaitable[None]]) -> Unsubscribe:
        """Receive the complete event params, including session_id and extension fields."""
        return self._listen(self._raw, handler)

    async def events(self) -> AsyncIterator[BaseModel]:
        """Yield validated payloads of known events from the start of iteration."""
        queue: asyncio.Queue[BaseModel] = asyncio.Queue(self._queue_size)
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

    async def _dispatch(self, listeners: list[Handler], value: Any) -> None:
        for handler in tuple(listeners):
            try:
                await handler(value)
            except Exception as exc:
                self._channel.report(exc)

    async def _event(self, frame: Frame) -> None:
        params = event_params(frame)
        name = params["type"]
        await self._dispatch(self._raw, params)
        model = NOTIFICATIONS.get(name)
        if model is not None:
            try:
                payload = incoming(model, params.get("payload", {}), frame)
            except GatewayProtocolError as exc:
                self._channel.report(exc)
            else:
                await self._dispatch(self._listeners[name], payload)
                for queue in tuple(self._streams):
                    await queue.put(payload)

    async def _server_request(self, frame: Frame) -> Any:
        method = frame["method"]
        handler = self._handlers.get(method)
        if handler is None:
            raise UnhandledRequest(method)
        p, r = SERVER_REQUESTS[method]
        params = incoming(p, frame.get("params", {}), frame)
        result = await handler(params)
        return outgoing(r, result)
