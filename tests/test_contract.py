import asyncio

import pytest
from pydantic import ValidationError

from hermes_gateway_client import GatewayDisconnectedError, HermesGatewayClient
from hermes_gateway_client._generated.api import GatewayFacade
from hermes_gateway_client._generated.registry import (
    CANONICAL_METHODS,
    CLIENT_METHODS,
    NOTIFICATIONS,
    SERVER_REQUESTS,
)
from hermes_gateway_client.channel import Channel, decode
from hermes_gateway_client.codegen import identifier
from hermes_gateway_client.models import ApprovalResult, PingParams, SeedMessage
from hermes_gateway_client.testing import FakeGateway


def test_all_pinned_methods_have_facade_entries():
    async def invoke(method, params, timeout):
        raise AssertionError(method)

    facade = GatewayFacade(invoke)
    functions = []
    for method in CLIENT_METHODS | CANONICAL_METHODS:
        namespace, dot, leaf = method.partition(".")
        owner = getattr(facade, identifier(namespace)) if dot else facade
        functions.append(getattr(owner, identifier(leaf or method)))
    assert len(set(functions)) == len(functions)
    assert (
        len(CLIENT_METHODS),
        len(CANONICAL_METHODS),
        len(NOTIFICATIONS),
        len(SERVER_REQUESTS),
    ) == (
        265,
        54,
        80,
        16,
    )


def test_outgoing_models_and_enums():
    assert ApprovalResult(choice="deny").choice == "deny"
    with pytest.raises(ValidationError):
        PingParams.model_validate({"surprise": 1})
    with pytest.raises(ValidationError):
        SeedMessage.model_validate({"role": "user", "surprise": 1})


async def test_stalled_event_consumer_closes_connection():
    gateway = FakeGateway()
    transport = await gateway.open(gateway.connection)
    ready = decode(await transport.recv())
    errors = asyncio.Queue()
    started = asyncio.Event()

    async def event(frame):
        started.set()
        await asyncio.Future()

    async def request(frame):
        raise AssertionError(frame)

    channel = Channel(
        transport, event, request, errors.put_nowait, queue_size=1, stall_timeout=0.05
    )
    channel.start(ready, heartbeat=False)
    try:
        await asyncio.wait_for(started.wait(), 1)
        pending = asyncio.create_task(channel.request("plugin.test", {}, timeout=1))
        await asyncio.wait_for(gateway.receive(), 1)
        for _ in range(3):
            gateway.event("message.delta", {"text": "part"})
        with pytest.raises(GatewayDisconnectedError):
            await pending
        await asyncio.wait_for(errors.get(), 1)
    finally:
        await channel.close()


async def test_unsubscribe_and_reinstall_same_server_handler():
    gateway = FakeGateway()

    async def approve(req):
        return ApprovalResult(choice="deny")

    def setup(client):
        remove = client.handle("approval")(approve)
        remove()
        client.handle("approval")(approve)
        remove()

    async with HermesGatewayClient.connect(
        gateway.connection, setup=setup, transport_factory=gateway.open
    ):
        await gateway.receive()
        gateway.request("srq-1", "approval", {"session_id": "s", "request_id": "r"})
        reply = await asyncio.wait_for(gateway.receive(), 1)
        assert reply["result"] == {"choice": "deny"}
