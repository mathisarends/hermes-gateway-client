# hermes-gateway-client

An unofficial async Python client for the Hermes Agent WebSocket gateway. The OpenRPC contract defines the typed methods, events, and server requests. The client requires Python 3.11 or later, Pydantic v2, and `websockets`. To install it from this checkout, run `pip install .`.

## Run a conversation

Pass a `Connection` with the URL and subprotocols from `hermes gateway attach --json`, or an async provider that returns a fresh `Connection`. Each connection consumes its ticket.

```python
import asyncio
from collections.abc import Awaitable, Callable

from hermes_gateway_client import Connection, HermesGatewayClient
from hermes_gateway_client.events import (
    ApprovalRequest,
    ClarifyRequest,
    MessageDelta,
    ToolStart,
)


async def chat(provider: Callable[[], Awaitable[Connection]]) -> None:
    async with HermesGatewayClient.connect(provider) as client:
        session = await client.sessions.create(cwd="/workspace")

        async with session.prompt("How is AAPL doing?") as turn:
            async for event in turn:
                match event:
                    case MessageDelta(payload=p):
                        print(p.text or "", end="", flush=True)
                    case ToolStart(payload=p):
                        print(f"\n[{p.name}]")
                    case ApprovalRequest() as req:
                        choice = await asyncio.to_thread(
                            input, f"Allow {req.payload.command} once? [y/N] "
                        )
                        await req.respond("once" if choice.lower() == "y" else "deny")
                    case ClarifyRequest() as req:
                        answers = {
                            q.qid: await asyncio.to_thread(input, q.question + " ")
                            for q in req.payload.questions
                        }
                        await req.respond(answers=answers)

        print(turn.result.usage)
```

A turn subscribes before submitting the prompt and ends on its own `message.complete`. Its `result` is the validated `MessageCompletePayload`, including usage and the final status. Separate sessions can stream concurrently. If you leave a turn early, the gateway can keep running it. The session accepts another prompt once the previous completion arrives.

## Events and gateway methods

`hermes_gateway_client.events.GatewayEvent` is a Pydantic union discriminated by `type`. All 80 variants have a named `EventType` member, a typed payload and session metadata. For example, `EventType.CONNECTION_UPDATE.value` is `"connection.update"`. Use `client.events()` to iterate over known notifications across the connection. A prompt yields `TurnEvent`, which also includes answerable approval and clarification requests. Pass an async `on_event` callback to `connect` for raw envelopes, including unknown event types.

The client advertises server-request support during the handshake. Approvals and questions for an active turn go to its iterator. For other requests, pass the optional typed `handlers` mapping to `connect`. The gateway's handshake response is available as `client.capabilities` and its initial settings as `client.ready`. Pass `identity` to identify the client in a second capabilities call. When heartbeat support is advertised, the client pings every 15 seconds and closes the connection after 45 seconds without a response.

The generated RPC namespaces expose the entire contract. For example, use `await client.agents.list()` to list background processes or `await client.session.events_since(session_id="s", last_seen=0, replay_epoch="epoch")` for replay. Pass request fields as keyword arguments, for example `await client.voice.tts(text="Hello")`. Omitted fields stay absent on the wire. Explicit `None` sends JSON null when the contract permits it. Methods accept a per-call `timeout`. For `cli.exec`, `timeout` is a gateway parameter and `rpc_timeout` controls the client deadline. Request and result models live next to their namespace, for example `hermes_gateway_client.domains.voice.models`. The negotiated `client.dialect` determines which schema applies to direct calls. Use `await client.call(method, params)` for plugin RPCs.

## Errors and retries

| Exception | Meaning |
| --- | --- |
| `GatewayConnectError` | Connection setup or the handshake failed. |
| `GatewayNotSentError` | The connection was already closed when the client tried to send the request. It is safe to retry. |
| `GatewayDisconnectedError` | The connection closed while the request was in flight. The outcome is unknown. |
| `GatewayTimeoutError` | The request timed out. The default timeout is 30 seconds. The outcome is unknown. |
| `GatewayRPCError` | The server returned a JSON-RPC error with `code`, `message`, and `data`. |
| `GatewayProtocolError` | The client received an invalid frame. For model validation failures, `validation_error` holds the Pydantic error and `frame` holds the received frame. |

If the outcome is unknown, retry only idempotent requests. Pass a synchronous `on_error` callback to observe errors from event processing, server request handlers, and background tasks.

## Development

```console
uv run pre-commit install
uv run pre-commit run --all-files
uv run ruff check
uv run ruff format --check
uv run --extra codegen ty check
uvx --python 3.12 --from smelt-cli==0.21.0 smelt check --fail-on warning
uv run pytest
uv run --extra codegen hermes-gateway-codegen --check
```

Each RPC namespace has its own package. For example, `hermes_gateway_client/domains/agents/methods.py` defines `AgentsMethods`, and `domains/agents/models.py` contains its request and result types. Types used by several namespaces live in `hermes_gateway_client.domains.models`. For example, import `CanonicalSessionRef` from there. Request models reject unknown fields and incoming models retain them. Generated declarations keep explicit field metadata for constraints, aliases, and contract-specific titles. Jinja templates in `hermes_gateway_client/codegen/templates/` define the RPC methods and event classes. Each generated method names the request and result model of the dialects that define it, so the SDK needs no central method registry. Ruff runs with every rule selected on generated and handwritten Python; `pyproject.toml` lists each exception with its reason. ty checks the types. Smelt enforces the package boundaries, import graph, visibility and naming conventions declared in `smelt.yml`. Its skill for coding agents lives in `.agents/skills/smelt`; refresh it with `smelt skill install --force` after upgrading Smelt. Smelt runs on a separate Python 3.12 interpreter so the client can still run on Python 3.11.

Run `hermes-gateway-codegen` without `--check` to update the generated sources. The generator uses Hermes commit `5db6268e3ecb67fc1ff5a0d9be905228612ec519` by default. To generate from another revision, pass `--version TAG_OR_SHA`. To use a downloaded contract, pass `--contract FILE` and its corresponding `--version`. `hermes_gateway_client.contract` records the Hermes revision and the SHA-256 hash of the original contract bytes. [Pinned OpenRPC contract](https://github.com/NousResearch/hermes-agent/blob/5db6268e3ecb67fc1ff5a0d9be905228612ec519/apps/shared/src/gateway-contract.openrpc.json)

`hermes_gateway_client.testing.FakeGateway` provides a single in-memory connection for tests. Pass `fake.connection` and `transport_factory=fake.open` to `connect`. Use `await fake.receive()` to read the next frame sent by the client, including the handshake request. Use `fake.event`, `fake.request`, and `fake.respond` to send events, requests, and responses from the gateway.
