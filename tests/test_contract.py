import asyncio
import inspect
from typing import get_type_hints

import pytest
from pydantic import ValidationError

from hermes_gateway_client import GatewayDisconnectedError, HermesGatewayClient
from hermes_gateway_client._model import RequestParams
from hermes_gateway_client.api import GatewayFacade
from hermes_gateway_client.channel import Channel, decode
from hermes_gateway_client.codegen import identifier
from hermes_gateway_client.domains import VoiceApi
from hermes_gateway_client.domains.a2a.models import A2aForwardParams, A2aForwardResult
from hermes_gateway_client.domains.models import CanonicalSessionRef
from hermes_gateway_client.models import (
    ApprovalResult,
    PingParams,
    SeedMessage,
    VoiceToggleParams,
)
from hermes_gateway_client.registry import (
    CANONICAL_METHODS,
    CLIENT_METHODS,
    NOTIFICATIONS,
    SERVER_REQUESTS,
)
from hermes_gateway_client.rpc import RpcExecutor
from hermes_gateway_client.testing import FakeGateway


def test_all_pinned_methods_have_facade_entries():
    async def invoke(method, params, timeout):
        raise AssertionError(method)

    facade = GatewayFacade(RpcExecutor(invoke, CLIENT_METHODS))
    functions = []
    for method in CLIENT_METHODS | CANONICAL_METHODS:
        namespace, dot, leaf = method.partition(".")
        owner = getattr(facade, identifier(namespace)) if dot else facade
        fn = getattr(owner, identifier(leaf or method))
        functions.append(fn)
        schemas = [
            table[method][0]
            for table in (CLIENT_METHODS, CANONICAL_METHODS)
            if method in table
        ]
        fields = set().union(*(schema.model_fields for schema in schemas))
        required = set.intersection(
            *(
                {
                    name
                    for name, field in schema.model_fields.items()
                    if field.is_required()
                }
                for schema in schemas
            )
        )
        deadline = "rpc_timeout" if "timeout" in fields else "timeout"
        signature = inspect.signature(fn)
        assert signature.parameters.keys() == fields | {deadline}, method
        assert all(p.kind == p.KEYWORD_ONLY for p in signature.parameters.values()), (
            method
        )
        assert {
            p.name for p in signature.parameters.values() if p.default is p.empty
        } == required, method
        assert get_type_hints(fn).keys() == fields | {deadline, "return"}, method
        assert all(issubclass(schema, RequestParams) for schema in schemas)
    assert len(set(functions)) == len(functions)
    assert (
        len(CLIENT_METHODS),
        len(CANONICAL_METHODS),
        len(NOTIFICATIONS),
        len(SERVER_REQUESTS),
    ) == (265, 54, 80, 16)


async def test_generated_calls_pass_models_and_preserve_wire_fields():
    sent = []

    async def request(method, params, timeout):
        sent.append((method, params, timeout))
        if method == "voice.toggle":
            return {"result": {"enabled": False, "record_key": "v", "tts": False}}
        return {"result": {"blocked": False, "code": 0, "output": ""}}

    class RecordingExecutor(RpcExecutor):
        async def execute(self, *, method, params, timeout):
            if method == "voice.toggle":
                assert isinstance(params, VoiceToggleParams)
            return await super().execute(method=method, params=params, timeout=timeout)

    facade = GatewayFacade(RecordingExecutor(request, CLIENT_METHODS))
    assert isinstance(facade.voice, VoiceApi)
    assert (await facade.voice.toggle()).enabled is False
    await facade.voice.toggle(action="off", profile=None, timeout=8)
    await facade.cli.exec(argv=["version"], timeout=0, rpc_timeout=4)
    with pytest.raises(ValidationError):
        await facade.cli.exec(argv=["version"], timeout="0")
    assert sent == [
        ("voice.toggle", {}, 30),
        ("voice.toggle", {"action": "off", "profile": None}, 8),
        ("cli.exec", {"argv": ["version"], "timeout": 0}, 4),
    ]


def test_outgoing_models_and_enums():
    assert ApprovalResult(choice="deny").choice == "deny"
    with pytest.raises(ValidationError):
        PingParams.model_validate({"surprise": 1})
    with pytest.raises(ValidationError):
        SeedMessage.model_validate({"role": "user", "surprise": 1})


def test_a2a_models_keep_their_contract_after_inheriting_field_policies():
    params = A2aForwardParams.model_json_schema()
    assert params["additionalProperties"] is False
    assert params["properties"]["context_id"] == {
        "title": "Context Id",
        "type": "string",
    }
    result = A2aForwardResult.model_json_schema()
    assert result["additionalProperties"] is True
    assert "outcome" in result["required"]
    assert {"type": "null"} in result["properties"]["outcome"]["anyOf"]
    assert A2aForwardResult.model_fields["ref"].annotation is CanonicalSessionRef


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


async def test_connect_registers_server_handlers_before_handshake():
    gateway = FakeGateway()

    async def approve(req):
        return ApprovalResult(choice="deny")

    async with HermesGatewayClient.connect(
        gateway.connection,
        handlers={"approval": approve},
        transport_factory=gateway.open,
    ):
        await gateway.receive()
        gateway.request("srq-1", "approval", {"session_id": "s", "request_id": "r"})
        reply = await asyncio.wait_for(gateway.receive(), 1)
        assert reply["result"] == {"choice": "deny"}
