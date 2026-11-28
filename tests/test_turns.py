import asyncio

import pytest
from pydantic import TypeAdapter

from hermes_gateway_client import (
    GatewayDisconnectedError,
    GatewayError,
    HermesGatewayClient,
)
from hermes_gateway_client._generated.registry import NOTIFICATIONS
from hermes_gateway_client.events import (
    ApprovalRequest,
    ClarifyRequest,
    EventType,
    GatewayEvent,
    MessageComplete,
    MessageDelta,
    ToolStart,
    TurnEvent,
)
from hermes_gateway_client.testing import FakeGateway


async def create_session(client, peer, canonical):
    pending = asyncio.create_task(client.sessions.create(cwd="/workspace"))
    request = await peer.receive()
    assert request["method"] == "session.create"
    assert request["params"]["cwd"] == "/workspace"
    snapshot = {
        "session_id": "s",
        "stored_session_id": "s",
        "message_count": 0,
        "messages": [],
        "info": {},
    }
    if canonical:
        assert request["params"]["request_id"]
        snapshot.update(
            info={"desktop_protocol": "hermes-gateway-v1"},
            running=False,
            authority_epoch=1,
            replay_epoch="epoch",
            last_sequence=0,
            subscription_id="sub",
            revision=1,
            execution_generation=0,
            pending=[],
            prompts=[],
        )
    peer.respond(request["id"], snapshot)
    return await pending


@pytest.mark.parametrize("canonical", [False, True])
async def test_conversation(canonical):
    peer = FakeGateway(canonical=canonical)

    async def provider():
        return peer.connection

    async def gateway():
        request = await peer.receive()
        assert request["method"] == "prompt.submit"
        assert request["params"]["text"] == "Hello"
        peer.event("message.complete", {"text": "other session"}, session_id="other")
        peer.event(
            "message.complete",
            {"text": "other turn"},
            session_id="s",
            admission_id="other",
        )
        peer.event("message.delta", {"text": "Hi"}, session_id="s", admission_id="a")
        receipt = {"status": "streaming", "admission_id": "a"}
        if canonical:
            receipt = {
                "admission_id": "a",
                "ref": {"profile_id": "p", "session_id": "s"},
                "sequence": 1,
                "status": "started",
                "outcome": None,
                "authority_epoch": 1,
                "execution_generation": 2,
            }
        peer.respond(request["id"], receipt)
        peer.event("tool.start", {"tool_id": "t", "name": "lookup"}, session_id="s")
        for method in ("approval", "clarify"):
            if canonical:
                peer.event(
                    method + ".request",
                    {
                        "kind": method,
                        "prompt_id": "q",
                        "execution_generation": 2,
                        "choices": ["once", "deny"],
                        "question": "Which?",
                    },
                    session_id="s",
                    admission_id="a",
                )
            else:
                params = (
                    {"request_id": "q"}
                    if method == "approval"
                    else {"questions": [{"qid": "q", "question": "Which?"}]}
                )
                peer.request("srq-" + method, method, {"session_id": "s", **params})
            reply = await peer.receive()
            if canonical:
                assert reply["method"] == method + ".respond"
                assert reply["params"] == {
                    "session_id": "s",
                    "execution_generation": 2,
                    "prompt_id": "q",
                    **({"choice": "once"} if method == "approval" else {"answer": "A"}),
                }
                peer.respond(reply["id"], {"status": "resolved", "prompt_id": "q"})
            else:
                assert reply["id"] == "srq-" + method
                assert reply["result"] == (
                    {"choice": "once"}
                    if method == "approval"
                    else {"answers": {"q": "A"}, "outcome": "submitted"}
                )
        peer.event(
            "message.complete",
            {"text": "done", "usage": {"total": 7}},
            session_id="s",
            admission_id="a",
        )

    async with (
        asyncio.timeout(7),
        HermesGatewayClient.connect(provider, transport_factory=peer.open) as client,
    ):
        assert (await peer.receive())["params"] == {"server_requests": True}
        session = await create_session(client, peer, canonical)
        async with asyncio.TaskGroup() as workers:
            workers.create_task(gateway())
            seen = set()
            async with session.prompt("Hello") as turn:
                async for event in turn:
                    seen.add(type(event))
                    match event:
                        case MessageDelta(payload=p):
                            assert p.text == "Hi"
                        case ToolStart(payload=p):
                            assert p.name == "lookup"
                        case ApprovalRequest() as request:
                            await request.respond("once")
                            with pytest.raises(GatewayError):
                                await request.respond("once")
                        case ClarifyRequest() as request:
                            await request.respond(answers={"q": "A"})
            assert seen == {
                MessageDelta,
                ToolStart,
                ApprovalRequest,
                ClarifyRequest,
                MessageComplete,
            }
            assert turn.result.text == "done" and turn.result.usage.total == 7


def test_discriminated_schema_covers_the_entire_contract():
    adapter = TypeAdapter(GatewayEvent)
    assert set(adapter.json_schema()["discriminator"]["mapping"]) == set(NOTIFICATIONS)
    assert set(TypeAdapter(TurnEvent).json_schema()["discriminator"]["mapping"]) == set(
        NOTIFICATIONS
    ) | {"approval", "clarify"}
    event = adapter.validate_json(
        '{"type":"message.delta","session_id":"s","payload":{"text":"ok"}}'
    )
    assert isinstance(event, MessageDelta)
    assert event.type is EventType.MESSAGE_DELTA
    assert event.model_dump(mode="json")["type"] == "message.delta"


async def test_turn_disconnect():
    peer = FakeGateway()

    async def disconnect():
        request = await peer.receive()
        peer.respond(request["id"], {"status": "streaming"})
        await peer.disconnect()

    async with (
        asyncio.timeout(5),
        HermesGatewayClient.connect(
            peer.connection, transport_factory=peer.open, on_error=lambda exc: None
        ) as client,
    ):
        await peer.receive()
        session = await create_session(client, peer, False)
        async with asyncio.TaskGroup() as workers:
            workers.create_task(disconnect())
            with pytest.raises(GatewayDisconnectedError):
                async with session.prompt("Hello") as turn:
                    async for _ in turn:
                        pytest.fail("Unexpected event")


async def test_rpc_with_optional_params_and_withdrawn_turn_request():
    peer = FakeGateway()

    async def emit():
        request = await peer.receive()
        peer.respond(request["id"], {"status": "streaming"})
        peer.request("ask", "approval", {"session_id": "s", "request_id": "q"})

    async with (
        asyncio.timeout(5),
        HermesGatewayClient.connect(
            peer.connection, transport_factory=peer.open
        ) as client,
    ):
        await peer.receive()
        call = asyncio.create_task(client.agents.list())
        request = await peer.receive()
        assert request["method"] == "agents.list" and request["params"] == {}
        peer.respond(request["id"], {"processes": []})
        assert (await call).processes == []
        session = await create_session(client, peer, False)
        async with asyncio.TaskGroup() as workers:
            workers.create_task(emit())
            async with session.prompt("Hello") as turn:
                stream = aiter(turn)
                request_event = await anext(stream)
                assert isinstance(request_event, ApprovalRequest)
                peer.event(
                    "request.cancel",
                    {"id": "ask", "method": "approval", "reason": "expired"},
                    session_id="s",
                )
                assert (await anext(stream)).type == EventType.REQUEST_CANCEL
                with pytest.raises(GatewayError, match="withdrawn"):
                    await request_event.respond("once")
                peer.event("message.complete", {"text": "done"}, session_id="s")
                assert isinstance(await anext(stream), MessageComplete)
                await stream.aclose()
