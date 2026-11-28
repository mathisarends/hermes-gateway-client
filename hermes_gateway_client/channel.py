"""Bidirectional JSON-RPC. The reader never executes an application callback inline."""

import asyncio
import itertools
import json
from collections.abc import Awaitable, Callable, Coroutine
from typing import Any

from .errors import (
    INTERNAL_ERROR,
    METHOD_NOT_FOUND,
    GatewayDisconnectedError,
    GatewayNotSentError,
    GatewayProtocolError,
    GatewayRPCError,
    GatewayTimeoutError,
)
from .transport import Transport

Frame = dict[str, Any]
EventHandler = Callable[[Frame], Awaitable[None]]
RequestHandler = Callable[[Frame], Awaitable[Any]]
ErrorHandler = Callable[[Exception], None]
HEARTBEAT_INTERVAL = 15.0
HEARTBEAT_DEADLINE = 45.0


class UnhandledRequestError(GatewayRPCError):
    """No handler serves a request the gateway sent to the client."""

    def __init__(self, method: str) -> None:
        super().__init__(METHOD_NOT_FOUND, f"Unhandled server request {method}")


def decode(raw: str) -> Frame:
    """Parse a text frame into a JSON-RPC 2.0 object."""
    try:
        frame = json.loads(raw)
    except ValueError as exc:
        message = "Invalid JSON"
        raise GatewayProtocolError(message, raw) from exc
    if not isinstance(frame, dict) or frame.get("jsonrpc") != "2.0":
        message = "Expected a JSON-RPC 2.0 object"
        raise GatewayProtocolError(message, frame)
    return frame


def event_params(frame: Frame) -> Frame:
    """Return the envelope of an event notification."""
    params = frame.get("params")
    if (
        frame.get("method") != "event"
        or "id" in frame
        or not isinstance(params, dict)
        or not isinstance(params.get("type"), str)
    ):
        message = "Invalid event envelope"
        raise GatewayProtocolError(message, frame)
    return params


def _settle(frame: Frame, future: asyncio.Future[Frame]) -> None:
    """Resolve a pending request with the result or error of its response."""
    if "result" in frame and "error" not in frame:
        future.set_result(frame)
        return
    error = frame.get("error")
    if (
        "result" not in frame
        and isinstance(error, dict)
        and type(error.get("code")) is int
        and isinstance(error.get("message"), str)
    ):
        future.set_exception(
            GatewayRPCError(error["code"], error["message"], error.get("data"))
        )
    else:
        future.set_exception(GatewayProtocolError("Invalid JSON-RPC response", frame))


class Channel:
    """One JSON-RPC connection: requests, served requests and ordered events."""

    def __init__(
        self,
        transport: Transport,
        *,
        on_event: EventHandler,
        on_request: RequestHandler,
        on_error: ErrorHandler,
        queue_size: int = 256,
        stall_timeout: float = 30,
    ) -> None:
        if queue_size < 1:
            message = "queue_size must be positive"
            raise ValueError(message)
        self._transport = transport
        self._on_event = on_event
        self._on_request = on_request
        self._on_error = on_error
        self._queue: asyncio.Queue[Frame] = asyncio.Queue(queue_size)
        self._stall_timeout = stall_timeout
        self._pending: dict[int, asyncio.Future[Frame]] = {}
        self._requests: dict[str | int, asyncio.Task[None]] = {}
        self._tasks: set[asyncio.Task[None]] = set()
        self._ids = itertools.count(1)
        self._pings: set[str] = set()
        self._last_response = 0.0
        self.closed = asyncio.Event()
        self.failure: Exception | None = None
        self._closing: asyncio.Task[None] | None = None

    def report(self, error: Exception) -> None:
        """Pass a background failure to the application's error callback."""
        try:
            self._on_error(error)
        except Exception as exc:  # noqa: BLE001 -- an application callback may fail in any way
            asyncio.get_running_loop().call_exception_handler(
                {"message": "Gateway error callback failed", "exception": exc}
            )

    def start(self, ready: Frame, *, heartbeat: bool) -> None:
        """Begin reading; the already received ready event is delivered first."""
        self._queue.put_nowait(ready)
        self._spawn(self._read())
        self._spawn(self._events())
        if heartbeat:
            self._spawn(self._heartbeat())

    async def close(self) -> None:
        """Close the connection and wait for its background tasks."""
        self._stop()
        await asyncio.gather(*self._tasks, return_exceptions=True)
        if self._closing is not None:
            await self._closing

    async def request(self, method: str, params: Any, timeout: float) -> Frame:
        """Send a request and return the response frame that carries its result."""
        if self.closed.is_set() or not self._transport.is_open:
            message = "Connection closed before send"
            raise GatewayNotSentError(message)
        ident = next(self._ids)
        wire = json.dumps(
            {"jsonrpc": "2.0", "id": ident, "method": method, "params": params},
            allow_nan=False,
        )
        future: asyncio.Future[Frame] = asyncio.get_running_loop().create_future()
        self._pending[ident] = future
        try:
            async with asyncio.timeout(timeout):
                await self._send_request(method, wire)
                return await future
        except TimeoutError as exc:
            message = f"Timed out waiting for {method}"
            raise GatewayTimeoutError(message) from exc
        finally:
            self._pending.pop(ident, None)
            if not future.done():
                future.cancel()
            elif not future.cancelled():
                future.exception()

    async def _send_request(self, method: str, wire: str) -> None:
        try:
            await self._transport.send(wire)
        except Exception as exc:
            # Whatever the transport raised, the connection is no longer usable.
            self._stop(exc)
            message = f"Connection failed sending {method}"
            raise GatewayDisconnectedError(message) from exc

    def _spawn(self, work: Coroutine[Any, Any, None]) -> asyncio.Task[None]:
        task = asyncio.create_task(work)
        self._tasks.add(task)
        task.add_done_callback(self._finished)
        return task

    def _finished(self, task: asyncio.Task[None]) -> None:
        self._tasks.discard(task)
        if task.cancelled():
            return
        exc = task.exception()
        if isinstance(exc, Exception):
            self._stop(exc)

    def _stop(self, cause: Exception | None = None) -> None:
        if self.closed.is_set():
            return
        self.failure = cause
        self.closed.set()
        for future in self._pending.values():
            if not future.done():
                future.set_exception(
                    GatewayDisconnectedError("Connection closed with request in flight")
                )
        for task in self._tasks:
            task.cancel()
        self._closing = asyncio.create_task(self._transport.close())
        if cause is not None:
            self.report(cause)

    async def _heartbeat(self) -> None:
        clock = asyncio.get_running_loop().time
        self._last_response = clock()
        while True:
            await asyncio.sleep(HEARTBEAT_INTERVAL)
            if self._pings and clock() - self._last_response >= HEARTBEAT_DEADLINE:
                message = "Heartbeat acknowledgement timed out"
                raise GatewayDisconnectedError(message)
            ident = f"heartbeat-{next(self._ids)}"
            self._pings.add(ident)
            ping = {"jsonrpc": "2.0", "id": ident, "method": "gateway.ping"}
            await self._transport.send(json.dumps({**ping, "params": {}}))

    async def _read(self) -> None:
        while True:
            raw = await self._transport.recv()
            frame = decode(raw)
            if "method" not in frame:
                self._receive_response(frame)
            elif "id" in frame:
                self._receive_request(frame)
            elif frame["method"] == "event":
                await self._receive_event(frame)

    def _receive_response(self, frame: Frame) -> None:
        ident = frame.get("id")
        if isinstance(ident, str) and ident in self._pings:
            self._acknowledged()
        elif (
            type(ident) is int
            and (future := self._pending.get(ident))
            and not future.done()
        ):
            self._acknowledged()
            _settle(frame, future)

    def _acknowledged(self) -> None:
        """Any response proves the gateway is alive."""
        self._pings.clear()
        self._last_response = asyncio.get_running_loop().time()

    def _receive_request(self, frame: Frame) -> None:
        ident = frame["id"]
        if (
            not isinstance(ident, (str, int))
            or isinstance(ident, bool)
            or ident in self._requests
            or not isinstance(frame["method"], str)
        ):
            message = "Invalid or duplicate server request"
            raise GatewayProtocolError(message, frame)
        self._requests[ident] = self._spawn(self._serve(ident, frame))

    async def _receive_event(self, frame: Frame) -> None:
        params = event_params(frame)
        payload = params.get("payload")
        if params["type"] == "request.cancel" and isinstance(payload, dict):
            key = payload.get("id")
            if isinstance(key, str) and (task := self._requests.pop(key, None)):
                task.cancel()
        await asyncio.wait_for(self._queue.put(frame), self._stall_timeout)

    async def _serve(self, ident: str | int, frame: Frame) -> None:
        reply: Frame = {"jsonrpc": "2.0", "id": ident}
        try:
            try:
                reply["result"] = await self._on_request(frame)
            except UnhandledRequestError as exc:
                reply["error"] = {"code": exc.code, "message": exc.message}
            except Exception as exc:  # noqa: BLE001 -- a handler may fail in any way; the gateway still needs an answer
                reply["error"] = {"code": INTERNAL_ERROR, "message": "Internal error"}
                self.report(exc)
            if self._requests.get(ident) is asyncio.current_task():
                await self._transport.send(json.dumps(reply, allow_nan=False))
        finally:
            if self._requests.get(ident) is asyncio.current_task():
                del self._requests[ident]

    async def _events(self) -> None:
        while True:
            frame = await self._queue.get()
            await asyncio.wait_for(self._on_event(frame), self._stall_timeout)
