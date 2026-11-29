# hermes-gateway-client

An unofficial async Python client for the Hermes Agent WebSocket gateway. The OpenRPC contract defines the typed methods, events, and server requests. The client requires Python 3.11 or later, Pydantic v2, and `websockets`. The package ships a client for Hermes v0.23.5. For another release, [generate your own](#generate-a-client-for-your-hermes-release).

## Run a conversation

Start the gateway with `hermes gateway run`, then run [examples/chat.py](examples/chat.py):

```python
import asyncio
import sys

from hermes_gateway_client import HermesGatewayClient, attach
from hermes_gateway_client.events import MessageDelta, ToolStart


async def chat(question: str) -> None:
    async with HermesGatewayClient.connect(attach) as client:
        session = await client.sessions.create()
        async with session.prompt(question) as turn:
            async for event in turn:
                match event:
                    case MessageDelta(payload=message):
                        print(message.text or "", end="", flush=True)
                    case ToolStart(payload=tool):
                        print(f"[{tool.name}]")
        print(f"\nstatus: {turn.result.status}")


if __name__ == "__main__":
    asyncio.run(chat(sys.argv[1]))
```

`attach` asks the `hermes` command for a one-time ticket, once per connection. To reach a gateway another way, pass a `Connection` with its URL and subprotocols, or an async function that returns a fresh one.

A turn subscribes before submitting the prompt and ends on its own `message.complete`. Its `result` is the validated `MessageCompletePayload`, including usage and the final status. Separate sessions can stream concurrently. If you leave a turn early, the gateway can keep running it. The session accepts another prompt once the previous completion arrives.

| Example | Shows |
| --- | --- |
| [chat.py](examples/chat.py) | Stream an answer |
| [approvals.py](examples/approvals.py) | Approve or deny commands and answer questions during a turn |
| [rpc.py](examples/rpc.py) | Call typed methods, handle missing ones and send untyped calls |
| [test_offline.py](examples/test_offline.py) | Test an application against an in-memory gateway |
| [generated_client](examples/generated_client) | An application with a client generated for its own Hermes release |

CI runs every example against a real Hermes gateway.

## Generate a client for your Hermes release

Run the generator from an environment of its own. It is not a dependency of your project:

```console
alias codegen='uvx --from "hermes-gateway-client[codegen] @ git+https://github.com/mathisarends/hermes-gateway-client@REVISION" hermes-gateway-codegen'

codegen generate src/app/hermes --version v0.23.4
```

This writes a self-contained package that you commit. Import it as `from app.hermes import HermesGatewayClient`. It has the same API as this library, needs only `pydantic` and `websockets`, and works under any package name.

| Command | Purpose | Exit status |
| --- | --- | --- |
| `generate DIR --version V` | Write the client for a Hermes tag, commit or `latest`. Without `--version`, keep the release the package was generated from. | 0, or 2 on failure |
| `check DIR` | Verify that the package is exactly what would be generated. | 0 in sync, 1 on drift, 2 on failure |
| `diff DIR --version V` | List what changed on the wire in another release, by default the latest. | 0 equal, 1 different, 2 on failure |

Pass `--contract FILE` to `generate` and `check` to work offline. The package records its release and the SHA-256 hash of the contract in `contract.py`, so `check` needs no configuration. Generated modules are exempt from Ruff. The generator replaces only modules it wrote itself, and it imports the new client before it changes any file.

Supported releases start at v0.23.1, the first one with `hermes gateway attach`. The generator refuses a contract that lacks something the client needs or whose names would shadow a member of the client.

To detect drift in the CI of your project, run the same commands with the same pinned `REVISION`:

```yaml
- uses: astral-sh/setup-uv@v7
- run: uv tool install "hermes-gateway-client[codegen] @ git+https://github.com/mathisarends/hermes-gateway-client@REVISION"
- run: hermes-gateway-codegen check src/app/hermes
```

Run `hermes-gateway-codegen diff src/app/hermes` on a schedule to learn about new releases.

## Events and gateway methods

`hermes_gateway_client.events.GatewayEvent` is a Pydantic union discriminated by `type`. All 80 variants have a named `EventType` member, a typed payload and session metadata. For example, `EventType.CONNECTION_UPDATE.value` is `"connection.update"`. Use `client.events()` to iterate over known notifications across the connection. A prompt yields `TurnEvent`, which also includes answerable approval and clarification requests.

The client advertises server-request support during the handshake. Approvals and questions for an active turn go to its iterator. The client replies with JSON-RPC method-not-found for other inbound requests or when the session has no active turn. The gateway's handshake response is available as `client.capabilities` and its initial settings as `client.ready`. To identify your application, call `client.client.capabilities(client=...)` after connecting. When heartbeat support is advertised, the client pings every 15 seconds and closes the connection after 45 seconds without a response.

The generated RPC namespaces expose every method of the contract. For example, use `await client.session.list(limit=5)` to list sessions or `await client.session.events_since(session_id="s", last_seen=0, replay_epoch="epoch")` for replay. Pass request fields as keyword arguments, for example `await client.voice.tts(text="Hello")`. Omitted fields stay absent on the wire. Explicit `None` sends JSON null when the contract permits it. Methods accept a per-call `timeout`. For `cli.exec`, `timeout` is a gateway parameter and `rpc_timeout` controls the client deadline. Request and result models live next to their namespace, for example `hermes_gateway_client.domains.voice.models`. Use `await client.call_untyped(method, params)` for plugin RPCs.

The client connects to hosts with a session authority, such as the gateway that `hermes gateway run` starts. `connect` refuses other hosts, for example a standalone dashboard, with a `GatewayConnectError`. Where the contract defines a method differently for hosts with and without a session authority, only the former is generated.

The contract covers every Hermes host and does not say which of them serves a method. A gateway answers a method it lacks with a `GatewayRPCError` whose `method_not_found` is true. Methods act on the real system: some spend money, upload diagnostics or start a login, so never call them indiscriminately.

## Errors and retries

| Exception | Meaning |
| --- | --- |
| `GatewayConnectError` | Connection setup or the handshake failed. |
| `GatewayNotSentError` | The connection was already closed when the client tried to send the request. It is safe to retry. |
| `GatewayDisconnectedError` | The connection closed while the request was in flight. The outcome is unknown. |
| `GatewayTimeoutError` | The request timed out. The default timeout is 30 seconds. The outcome is unknown. |
| `GatewayRPCError` | The server returned a JSON-RPC error with `code`, `message`, and `data`. |
| `GatewayProtocolError` | The client received an invalid frame. For model validation failures, `validation_error` holds the Pydantic error and `frame` holds the received frame. |

If the outcome is unknown, retry only idempotent requests. The client reports background failures through the exception handler of the running asyncio event loop.

## Development

```console
uv run pre-commit install
uv run pre-commit run --all-files
uv run ruff check
uv run ruff format --check
uv run --extra codegen ty check
uvx --python 3.12 --from smelt-cli==0.21.0 smelt check --fail-on warning
uv run --extra codegen pytest
uv run --extra codegen hermes-gateway-codegen check hermes_gateway_client
```

Each RPC namespace has its own package. For example, `hermes_gateway_client/domains/agents/methods.py` defines `AgentsMethods`, and `domains/agents/models.py` contains its request and result types. Types used by several namespaces live in `hermes_gateway_client.domains.models`. For example, import `CanonicalSessionRef` from there. Request models reject unknown fields and incoming models retain them. Generated declarations keep explicit field metadata for constraints, aliases, and contract-specific titles. Jinja templates in `hermes_gateway_client/codegen/templates/` define the RPC methods and event classes. Each generated method names its request and result model, so the SDK needs no central method registry. Ruff runs with every rule selected on generated and handwritten Python; `pyproject.toml` lists each exception with its reason. ty checks the types. Smelt enforces the package boundaries, import graph, visibility and naming conventions declared in `smelt.yml`. Its skill for coding agents lives in `.agents/skills/smelt`; refresh it with `smelt skill install --force` after upgrading Smelt. Smelt runs on a separate Python 3.12 interpreter so the client can still run on Python 3.11.

To move the library to another release, run `hermes-gateway-codegen generate hermes_gateway_client --version TAG`. [CI](.github/workflows/ci.yml) fails if the checked-in bindings differ from the pinned contract. A weekly [upstream check](.github/workflows/upstream.yml) fails when a new Hermes release changes the contract.

The live tests run every example against a real gateway. It uses a temporary home, a loopback model and a dead proxy, so it has no access to your Hermes data or the internet. To run them, point them at a Hermes installation:

```console
HERMES_EXECUTABLE=path/to/hermes HERMES_VERSION=v0.23.5 uv run --extra codegen pytest tests/live
```

`hermes_gateway_client.testing.FakeGateway` provides a single in-memory connection for tests. Pass `fake.connection` and `transport_factory=fake.open` to `connect`. Use `await fake.receive()` to read the next frame sent by the client, including the handshake request. Use `fake.event`, `fake.request`, and `fake.respond` to send events, requests, and responses from the gateway.
