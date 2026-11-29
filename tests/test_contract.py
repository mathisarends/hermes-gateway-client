import asyncio
import inspect
from typing import Any, get_type_hints

import pytest
from pydantic import ValidationError

from hermes_gateway_client import (
    GatewayDisconnectedError,
    GatewayRPCError,
    HermesGatewayClient,
)
from hermes_gateway_client.channel import Channel, decode
from hermes_gateway_client.domains import VoiceMethods
from hermes_gateway_client.domains.a2a.models import A2aForwardParams, A2aForwardResult
from hermes_gateway_client.domains.approval.models import ApprovalResult
from hermes_gateway_client.domains.gateway.models import PingParams
from hermes_gateway_client.domains.models import CanonicalSessionRef
from hermes_gateway_client.domains.session.models import SeedMessage
from hermes_gateway_client.events import SERVER_REQUESTS, EventType
from hermes_gateway_client.facade import GatewayFacade
from hermes_gateway_client.rpc import (
    CanonicalOnly,
    Contract,
    Dialect,
    PerDialect,
    RpcCaller,
    Schema,
)
from hermes_gateway_client.testing import FakeGateway
from hermes_gateway_client.validation import RequestParams


class _RecordedError(Exception):
    """Stops a generated method once its call has been recorded."""


class RecordingCaller(RpcCaller):
    """Records the contract and fields each generated method passes on."""

    def __init__(self) -> None:
        async def unused(method: str, params: Any, timeout: float) -> dict[str, Any]:
            raise AssertionError(method, params, timeout)

        super().__init__(unused, Dialect.LEGACY)
        self.calls: dict[str, tuple[Contract, set[str]]] = {}

    async def __call__(self, method, contract, _timeout, /, **fields):
        assert method not in self.calls, method
        self.calls[method] = (contract, set(fields))
        raise _RecordedError


def generated_methods(facade: GatewayFacade):
    owners = [
        facade,
        *(value for name, value in vars(facade).items() if name[0] != "_"),
    ]
    for owner in owners:
        for name, function in inspect.getmembers(owner, inspect.iscoroutinefunction):
            if not name.startswith("_"):
                yield function


async def test_generated_signatures_match_the_schemas_they_send():
    caller = RecordingCaller()
    facade = GatewayFacade(caller)
    for function in generated_methods(facade):
        signature = inspect.signature(function)
        required = {
            name for name, p in signature.parameters.items() if p.default is p.empty
        }
        seen = set(caller.calls)
        with pytest.raises(_RecordedError):
            await function(**dict.fromkeys(required))
        (method,) = set(caller.calls) - seen
        contract, sent = caller.calls[method]
        resolved = [contract.resolve(dialect) for dialect in Dialect]
        schemas = [schema.params for schema in resolved if schema is not None]
        fields = set().union(*(schema.model_fields for schema in schemas))
        deadline = "rpc_timeout" if "timeout" in fields else "timeout"
        assert sent == fields, method
        assert signature.parameters.keys() == fields | {deadline}, method
        assert all(p.kind == p.KEYWORD_ONLY for p in signature.parameters.values()), (
            method
        )
        assert required == set.intersection(
            *(
                {
                    name
                    for name, field in schema.model_fields.items()
                    if field.is_required()
                }
                for schema in schemas
            )
        ), method
        assert get_type_hints(function).keys() == fields | {deadline, "return"}, method
        assert all(issubclass(schema, RequestParams) for schema in schemas)
    kinds = [type(contract) for contract, _ in caller.calls.values()]
    assert {kind: kinds.count(kind) for kind in set(kinds)} == {
        Schema: 244,
        CanonicalOnly: 29,
        PerDialect: 21,
    }
    assert (len(EventType), len(SERVER_REQUESTS)) == (80, 16)


async def test_generated_calls_pass_models_and_preserve_wire_fields():
    sent = []

    async def request(method, params, timeout):
        sent.append((method, params, timeout))
        if method == "voice.toggle":
            return {"result": {"enabled": False, "record_key": "v", "tts": False}}
        return {"result": {"blocked": False, "code": 0, "output": ""}}

    facade = GatewayFacade(RpcCaller(request, Dialect.LEGACY))
    assert isinstance(facade.voice, VoiceMethods)
    assert (await facade.voice.toggle()).enabled is False
    await facade.voice.toggle(action="off", profile=None, timeout=8)
    await facade.cli.exec(argv=["version"], timeout=0, rpc_timeout=4)
    with pytest.raises(ValidationError):
        await facade.cli.exec(argv=["version"], timeout="0")  # ty: ignore[invalid-argument-type]
    assert sent == [
        ("voice.toggle", {}, 30),
        ("voice.toggle", {"action": "off", "profile": None}, 8),
        ("cli.exec", {"argv": ["version"], "timeout": 0}, 4),
    ]


async def test_calls_use_the_schema_of_the_negotiated_dialect():
    sent = []

    async def request(method, params, _timeout):
        sent.append((method, params))
        return {"result": {"code": 0, "stdout": "", "stderr": ""}}

    legacy = GatewayFacade(RpcCaller(request, Dialect.LEGACY))
    canonical = GatewayFacade(RpcCaller(request, Dialect.CANONICAL))
    await legacy.shell.exec(command="ls")
    await canonical.shell.exec(session_id="s", command="ls")
    with pytest.raises(ValidationError):
        await legacy.shell.exec(session_id="s", command="ls")
    with pytest.raises(ValidationError):
        await canonical.shell.exec(command="ls")
    with pytest.raises(GatewayRPCError, match="unavailable") as unavailable:
        await legacy.runtime.describe()
    assert unavailable.value.method_not_found
    assert sent == [
        ("shell.exec", {"command": "ls"}),
        ("shell.exec", {"session_id": "s", "command": "ls"}),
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
    started = asyncio.Event()

    async def event(_frame):
        started.set()
        await asyncio.Future()

    async def request(frame):
        raise AssertionError(frame)

    channel = Channel(
        transport, on_event=event, on_request=request, queue_size=1, stall_timeout=0.05
    )
    channel.start(ready, heartbeat=False)
    try:
        await asyncio.wait_for(started.wait(), 1)
        pending = asyncio.create_task(channel.request("plugin.test", {}, timeout=1))
        await asyncio.wait_for(gateway.receive(), 1)
        for _ in range(3):
            gateway.event("message.delta", {"text": "part"})
        with pytest.raises(GatewayDisconnectedError):
            await asyncio.wait_for(pending, 1)
    finally:
        await channel.close()


@pytest.mark.parametrize(
    ("method", "params"),
    [
        ("approval", {"session_id": "s", "request_id": "r"}),
        ("clarify", {"session_id": "s", "questions": []}),
        ("window.read", {}),
        ("future.request", {}),
    ],
)
async def test_unhandled_server_request_returns_method_not_found(method, params):
    gateway = FakeGateway()
    async with (
        asyncio.timeout(5),
        HermesGatewayClient.connect(gateway.connection, transport_factory=gateway.open),
    ):
        await gateway.receive()
        gateway.request("srq-1", method, params)
        reply = await gateway.receive()
        assert reply["id"] == "srq-1"
        assert reply["error"]["code"] == -32601
