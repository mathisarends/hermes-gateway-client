import asyncio
import json

import pytest
from pydantic import ValidationError
from websockets.asyncio.server import serve
from websockets.typing import Subprotocol

from hermes_gateway_client import (
    Connection,
    GatewayConnectError,
    GatewayDisconnectedError,
    GatewayNotSentError,
    GatewayProtocolError,
    GatewayRPCError,
    GatewayTimeoutError,
    HermesGatewayClient,
    channel,
)
from hermes_gateway_client.domains.approval.models import CanonicalApprovalParams
from hermes_gateway_client.domains.gateway.models import PingResult
from hermes_gateway_client.domains.message.models import MessageDeltaPayload
from hermes_gateway_client.domains.models import PromptResponseResult
from hermes_gateway_client.testing import FakeGateway


def connect(gateway, **kwargs):
    return HermesGatewayClient.connect(
        gateway.connection, transport_factory=gateway.open, **kwargs
    )


async def received(gateway):
    return await asyncio.wait_for(gateway.receive(), 1)


@pytest.mark.parametrize(
    ("cwd", "sent"),
    [(None, {}), ("/workspace", {"cwd": "/workspace", "cwd_explicit": True})],
)
async def test_sessions_never_send_a_null_working_directory(cwd, sent):
    gateway = FakeGateway()
    async with asyncio.timeout(5), connect(gateway) as client:
        await received(gateway)
        creating = asyncio.create_task(client.sessions.create(cwd=cwd))
        params = (await received(gateway))["params"]
        assert {k: v for k, v in params.items() if k.startswith("cwd")} == sent
        creating.cancel()
        await asyncio.gather(creating, return_exceptions=True)


async def test_handshake_and_concurrent_calls():
    gateway = FakeGateway()
    async with asyncio.timeout(5), connect(gateway) as client:
        assert client.ready.replay_epoch == "test"
        assert "approval" in client.capabilities.server_requests
        assert (await received(gateway))["params"] == {"server_requests": True}
        params = CanonicalApprovalParams(
            session_id="s", execution_generation=1, prompt_id="p", choice="deny"
        )
        approval = asyncio.create_task(
            client.approval.respond(
                session_id="s", execution_generation=1, prompt_id="p", choice="deny"
            )
        )
        ping = asyncio.create_task(client.ping())
        first, second = await received(gateway), await received(gateway)
        assert first["params"] == params.model_dump(exclude_unset=True)
        gateway.respond(second["id"], {"pong": True, "future_field": 4})
        gateway.respond(first["id"], {"status": "resolved", "prompt_id": "p"})
        assert isinstance(await approval, PromptResponseResult)
        pong = await ping
        assert isinstance(pong, PingResult)
        assert pong.model_extra == {"future_field": 4}


async def test_event_stream_skips_unknown_events_and_reports_invalid_payloads(
    monkeypatch,
):
    gateway = FakeGateway()
    errors = asyncio.Queue()
    monkeypatch.setattr(
        asyncio.get_running_loop(), "call_exception_handler", errors.put_nowait
    )
    async with asyncio.timeout(5), connect(gateway) as client:
        await received(gateway)
        stream = client.events()
        next_event = asyncio.create_task(anext(stream))
        gateway.event("plugin.future", {"value": 9})
        gateway.event("message.delta", {"text": []})
        gateway.event("message.delta", {"text": "hi", "extension": 2}, session_id="s")
        delta = (await next_event).payload
        assert isinstance(delta, MessageDeltaPayload)
        assert delta.text == "hi"
        assert delta.model_extra == {"extension": 2}
        error = (await errors.get())["exception"]
        assert isinstance(error, GatewayProtocolError)
        assert isinstance(error.validation_error, ValidationError)
        await stream.aclose()


async def test_invalid_result_rpc_error_timeout_and_disconnect():
    gateway = FakeGateway()
    async with asyncio.timeout(5), connect(gateway) as client:
        await received(gateway)
        ping = asyncio.create_task(client.ping())
        req = await received(gateway)
        gateway.respond(req["id"], {})
        with pytest.raises(GatewayProtocolError) as failure:
            await ping
        assert failure.value.frame["id"] == req["id"]
        assert isinstance(failure.value.validation_error, ValidationError)

        call = asyncio.create_task(client.call_untyped("plugin.missing", {}))
        req = await received(gateway)
        gateway.send(
            {"id": req["id"], "error": {"code": -32601, "message": "gone", "data": 4}}
        )
        with pytest.raises(GatewayRPCError) as rpc:
            await call
        assert rpc.value.method_not_found
        assert rpc.value.data == 4

        with pytest.raises(GatewayTimeoutError):
            await client.ping(timeout=0.01)
        gateway.respond((await received(gateway))["id"], {"pong": True})
        call = asyncio.create_task(client.ping())
        await received(gateway)
        await gateway.disconnect()
        with pytest.raises(GatewayDisconnectedError):
            await call
        with pytest.raises(GatewayNotSentError):
            await client.ping()


@pytest.mark.parametrize("case", ["subprotocol", "wrong_event", "timeout", "bad_ready"])
async def test_handshake_failures(case):
    gateway = FakeGateway(
        auto_ready=False,
        subprotocol="other" if case == "subprotocol" else "hermes-gateway-v1",
    )
    if case in ("wrong_event", "bad_ready"):
        gateway.event("gateway.ready" if case == "bad_ready" else "message.delta", {})
    with pytest.raises(GatewayConnectError):
        async with connect(gateway, connect_timeout=0.05):
            pytest.fail("unexpected successful handshake")
    assert not gateway.is_open


@pytest.mark.parametrize("authority", [{}, {"session_authority": False}])
async def test_a_host_without_session_authority_is_refused(authority):
    gateway = FakeGateway(auto_ready=False)
    ready = {"skin": {}, "change_events": True, "replay_epoch": "test"}
    gateway.event("gateway.ready", ready | authority)
    with pytest.raises(GatewayConnectError, match="no session authority"):
        async with connect(gateway):
            pytest.fail("unexpected successful handshake")
    assert not gateway.is_open


async def test_iterator_and_heartbeat(monkeypatch):
    monkeypatch.setattr(channel, "HEARTBEAT_INTERVAL", 0.015)
    monkeypatch.setattr(channel, "HEARTBEAT_DEADLINE", 0.06)
    gateway = FakeGateway(heartbeat=True, auto_pong=False)
    async with asyncio.timeout(5), connect(gateway) as client:
        await received(gateway)
        stream = client.events()
        delta = asyncio.create_task(anext(stream))
        gateway.event("message.delta", {"text": "yes"})
        assert isinstance(
            (await asyncio.wait_for(delta, 1)).payload, MessageDeltaPayload
        )
        assert (await received(gateway))["method"] == "gateway.ping"
        with pytest.raises(GatewayDisconnectedError) as disconnected:
            await anext(stream)
        assert isinstance(disconnected.value.__cause__, GatewayDisconnectedError)
        assert "Heartbeat" in str(disconnected.value.__cause__)


async def test_real_websocket():
    offered = []

    async def server(socket):
        offered.append(socket.request.headers["Sec-WebSocket-Protocol"])
        await socket.send(
            json.dumps(
                {
                    "jsonrpc": "2.0",
                    "method": "event",
                    "params": {
                        "type": "gateway.ready",
                        "payload": {
                            "skin": {},
                            "change_events": False,
                            "replay_epoch": "real",
                            "session_authority": True,
                        },
                    },
                }
            )
        )
        for expected, result in [
            ("client.capabilities", {"server_requests": []}),
            ("ping", {"pong": True}),
        ]:
            msg = json.loads(await socket.recv())
            assert msg["method"] == expected
            await socket.send(
                json.dumps({"jsonrpc": "2.0", "id": msg["id"], "result": result})
            )
        await socket.wait_closed()

    async with serve(
        server, "127.0.0.1", 0, subprotocols=[Subprotocol("hermes-gateway-v1")]
    ) as listener:
        port = listener.sockets[0].getsockname()[1]
        conn = Connection(
            f"ws://127.0.0.1:{port}/api/ws",
            ["hermes-gateway-v1", "hermes-gateway-ticket.abc"],
        )
        async with HermesGatewayClient.connect(conn) as client:
            assert (await client.ping()).pong
    assert offered == [", ".join(conn.protocols)]
