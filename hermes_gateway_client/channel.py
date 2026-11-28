"""Bidirectional JSON-RPC. The reader never executes an application callback inline."""

from __future__ import annotations

import asyncio
import itertools
import json
from collections.abc import Awaitable, Callable, Coroutine
from typing import Any

from .errors import (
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
HEARTBEAT_INTERVAL = 15.0
HEARTBEAT_DEADLINE = 45.0


class UnhandledRequest(GatewayRPCError):
    def __init__(self, method: str):
        super().__init__(-32601, f"Unhandled server request {method}")


def decode(raw: str) -> Frame:
    try:
        frame = json.loads(raw)
    except ValueError as exc:
        raise GatewayProtocolError("Invalid JSON", raw) from exc
    if not isinstance(frame, dict) or frame.get("jsonrpc") != "2.0":
        raise GatewayProtocolError("Expected a JSON-RPC 2.0 object", frame)
    return frame


def event_params(frame: Frame) -> Frame:
    params = frame.get("params")
    if (
        frame.get("method") != "event"
        or "id" in frame
        or not isinstance(params, dict)
        or not isinstance(params.get("type"), str)
    ):
        raise GatewayProtocolError("Invalid event envelope", frame)
    return params


class Channel:
    def __init__(
        self,
        transport: Transport,
        event: EventHandler,
        request: RequestHandler,
        error: Callable[[Exception], None],
        queue_size: int = 256,
        stall_timeout: float = 30,
    ):
        if queue_size < 1:
            raise ValueError("queue_size must be positive")
        self.transport = transport
        self._event, self._request, self._error = event, request, error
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
        try:
            self._error(error)
        except Exception as exc:
            asyncio.get_running_loop().call_exception_handler(
                {"message": "Gateway error callback failed", "exception": exc}
            )

    def _spawn(self, work: Coroutine[Any, Any, None]) -> asyncio.Task[None]:
        task = asyncio.create_task(work)
        self._tasks.add(task)
        task.add_done_callback(self._finished)
        return task

    def _finished(self, task: asyncio.Task[None]) -> None:
        self._tasks.discard(task)
        if not task.cancelled() and (exc := task.exception()) is not None:
            if isinstance(exc, Exception):
                self._stop(exc)

    def start(self, ready: Frame, heartbeat: bool) -> None:
        self._queue.put_nowait(ready)
        self._spawn(self._read())
        self._spawn(self._events())
        if heartbeat:
            self._spawn(self._heartbeat())

    async def _heartbeat(self) -> None:
        clock = asyncio.get_running_loop().time
        self._last_response = clock()
        while True:
            await asyncio.sleep(HEARTBEAT_INTERVAL)
            if self._pings and clock() - self._last_response >= HEARTBEAT_DEADLINE:
                raise GatewayDisconnectedError("Heartbeat acknowledgement timed out")
            ident = f"heartbeat-{next(self._ids)}"
            self._pings.add(ident)
            await self.transport.send(
                json.dumps(
                    {
                        "jsonrpc": "2.0",
                        "id": ident,
                        "method": "gateway.ping",
                        "params": {},
                    }
                )
            )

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
        self._closing = asyncio.create_task(self.transport.close())
        if cause is not None:
            self.report(cause)

    async def close(self) -> None:
        self._stop()
        await asyncio.gather(*self._tasks, return_exceptions=True)
        if self._closing is not None:
            await self._closing

    async def request(self, method: str, params: Any, timeout: float) -> Frame:
        if self.closed.is_set() or not self.transport.is_open:
            raise GatewayNotSentError("Connection closed before send")
        ident = next(self._ids)
        wire = json.dumps(
            {"jsonrpc": "2.0", "id": ident, "method": method, "params": params},
            allow_nan=False,
        )
        future: asyncio.Future[Frame] = asyncio.get_running_loop().create_future()
        self._pending[ident] = future
        try:
            async with asyncio.timeout(timeout):
                try:
                    await self.transport.send(wire)
                except Exception as exc:
                    self._stop(exc)
                    raise GatewayDisconnectedError(
                        f"Connection failed sending {method}"
                    ) from exc
                return await future
        except TimeoutError as exc:
            raise GatewayTimeoutError(f"Timed out waiting for {method}") from exc
        finally:
            self._pending.pop(ident, None)
            if not future.done():
                future.cancel()
            elif not future.cancelled():
                future.exception()

    async def _read(self) -> None:
        while True:
            frame = decode(await self.transport.recv())
            ident = frame.get("id")
            if "method" not in frame:
                if isinstance(ident, str) and ident in self._pings:
                    self._pings.clear()
                    self._last_response = asyncio.get_running_loop().time()
                elif (
                    type(ident) is int
                    and (future := self._pending.get(ident))
                    and not future.done()
                ):
                    self._pings.clear()
                    self._last_response = asyncio.get_running_loop().time()
                    self._response(frame, future)
            elif "id" in frame:
                if (
                    not isinstance(ident, (str, int))
                    or isinstance(ident, bool)
                    or ident in self._requests
                    or not isinstance(frame["method"], str)
                ):
                    raise GatewayProtocolError(
                        "Invalid or duplicate server request", frame
                    )
                self._requests[ident] = self._spawn(self._serve(ident, frame))
            elif frame["method"] == "event":
                params = event_params(frame)
                payload = params.get("payload")
                if params["type"] == "request.cancel" and isinstance(payload, dict):
                    key = payload.get("id")
                    if isinstance(key, str) and (task := self._requests.pop(key, None)):
                        task.cancel()
                await asyncio.wait_for(self._queue.put(frame), self._stall_timeout)

    @staticmethod
    def _response(frame: Frame, future: asyncio.Future[Frame]) -> None:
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
            future.set_exception(
                GatewayProtocolError("Invalid JSON-RPC response", frame)
            )

    async def _serve(self, ident: str | int, frame: Frame) -> None:
        reply: Frame = {"jsonrpc": "2.0", "id": ident}
        try:
            try:
                reply["result"] = await self._request(frame)
            except UnhandledRequest as exc:
                reply["error"] = {"code": exc.code, "message": exc.message}
            except Exception as exc:
                reply["error"] = {"code": -32603, "message": "Internal error"}
                self.report(exc)
            if self._requests.get(ident) is asyncio.current_task():
                await self.transport.send(json.dumps(reply, allow_nan=False))
        finally:
            if self._requests.get(ident) is asyncio.current_task():
                del self._requests[ident]

    async def _events(self) -> None:
        while True:
            frame = await self._queue.get()
            await asyncio.wait_for(self._event(frame), self._stall_timeout)
