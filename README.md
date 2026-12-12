# hermes-gateway-client

[![Python 3.11-3.14](https://img.shields.io/badge/python-3.11--3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)](pyproject.toml)
[![CI status](https://img.shields.io/github/actions/workflow/status/mathisarends/hermes-gateway-client/ci.yml?branch=main&style=for-the-badge&logo=githubactions&logoColor=white&label=CI)](https://github.com/mathisarends/hermes-gateway-client/actions/workflows/ci.yml)
[![Hermes v0.23.5](https://img.shields.io/badge/hermes-v0.23.5-8b5cf6?style=for-the-badge)](hermes_gateway_client/contract.py)

An unofficial typed async Python client for the
[Hermes Agent](https://github.com/NousResearch/hermes-agent) WebSocket gateway.

Stream an agent's answer, approve its commands and call any of the 293 gateway
methods. Methods, events and server requests are Pydantic models generated from the
gateway's OpenRPC contract, so your editor and type checker know every field.

Python **3.11-3.14**, Pydantic v2 and `websockets`. The package ships a client for
Hermes v0.23.5. For another release,
[generate your own](#generate-a-client-for-your-hermes-release).

## Run a conversation

The package is not on PyPI, so install it from GitHub. Then start the gateway:

```bash
uv add git+https://github.com/mathisarends/hermes-gateway-client
hermes gateway run
```

```python
import asyncio

from hermes_gateway_client import HermesGatewayClient, attach
from hermes_gateway_client.events import MessageDelta, ToolStart


async def main() -> None:
    async with HermesGatewayClient.connect(attach) as client:
        session = await client.sessions.create()
        async with session.prompt("What can you do?") as turn:
            async for event in turn:
                match event:
                    case MessageDelta(payload=message):
                        print(message.text or "", end="", flush=True)
                    case ToolStart(payload=tool):
                        print(f"[{tool.name}]")
        print(f"\nstatus: {turn.result.status}")


asyncio.run(main())
```

`attach` asks the `hermes` command for a one-time ticket, once per connection. To
reach a gateway another way, pass a `Connection` with its URL and subprotocols, or an
async function that returns a fresh one.

A turn subscribes before submitting the prompt and ends on its own
`message.complete`. Its `result` is the validated `MessageCompletePayload`, including
usage and the final status. Separate sessions can stream concurrently. If you leave a
turn early, the gateway can keep running it. The session accepts another prompt once
the previous completion arrives.

## Work with the gateway

### Approve commands during a turn

Approvals and questions arrive in the same event stream, and you answer them on the
event itself:

```python
from hermes_gateway_client import HermesGatewayClient
from hermes_gateway_client.events import ApprovalRequest


async def clean_up(client: HermesGatewayClient) -> None:
    session = await client.sessions.create()
    async with session.prompt("Clean up the build directory") as turn:
        async for event in turn:
            match event:
                case ApprovalRequest(payload=request):
                    print(f"approving once: {request.command}")
                    await event.respond("once")
    print(turn.result.text)
```

Respond with `"deny"` to refuse a command. [approvals.py](examples/approvals.py) also
answers the agent's questions.

### Call any gateway method

Every method of the contract is a typed method on the client, grouped by namespace:

```python
from hermes_gateway_client import GatewayRPCError, HermesGatewayClient


async def inspect(client: HermesGatewayClient) -> None:
    listed = await client.session.list(limit=5)
    print(f"sessions: {len(listed.sessions)}")

    try:
        await client.agents.list()
    except GatewayRPCError as exc:
        if not exc.method_not_found:
            raise
        print("agents.list: not available on this gateway")
```

The contract covers every Hermes host, so a gateway may lack a method. Methods act on
the real system: some spend money, upload diagnostics or start a login. Read
[gateway methods](docs/guides/methods.md) before you call them.

### Generate a client for your Hermes release

The generator writes a self-contained package into your project, with the same API as
this library. It runs in its own environment and is not a dependency:

```bash
uvx --from "hermes-gateway-client[codegen] @ git+https://github.com/mathisarends/hermes-gateway-client" \
  hermes-gateway-codegen generate src/app/hermes --version v0.23.4
```

Commit the result and import it as `from app.hermes import HermesGatewayClient`. The
`check` command finds drift in CI, and `diff` lists what another release changes on
the wire. Hermes v0.23.1 is the oldest supported release. See the
[codegen guide](docs/guides/codegen.md).

## Explore the client

| Task | Guide |
| --- | --- |
| Iterate over events and answer server requests | [Events](docs/guides/events.md) |
| Call typed methods and plugin RPCs | [Gateway methods](docs/guides/methods.md) |
| Decide whether a failed request is safe to retry | [Errors and retries](docs/guides/errors.md) |
| Generate a client and detect drift | [Codegen](docs/guides/codegen.md) |
| Test against an in-memory gateway | [Testing](docs/guides/testing.md) |
| Run the checks or move to another Hermes release | [Development](docs/contributing/development.md) |

CI runs every example against a real Hermes gateway:

| Example | Shows |
| --- | --- |
| [chat.py](examples/chat.py) | Stream an answer |
| [approvals.py](examples/approvals.py) | Approve or deny commands and answer questions during a turn |
| [rpc.py](examples/rpc.py) | Call typed methods, handle missing ones and send untyped calls |
| [test_offline.py](examples/test_offline.py) | Test an application against an in-memory gateway |
| [generated_client](examples/generated_client) | An application with a client generated for its own Hermes release |
