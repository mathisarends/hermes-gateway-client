# hermes-gateway-client

An unofficial async Python client for the Hermes Agent WebSocket gateway. The OpenRPC contract defines the typed methods, events, and server requests. The client requires Python 3.11 or later, Pydantic v2, and `websockets`. To install it from this checkout, run `pip install .`.

## Connecting and registering handlers

Pass the URL and subprotocols from `hermes gateway attach --json` to `Connection`. Each connection attempt requires a fresh ticket.

```python
from hermes_gateway_client import Connection, HermesGatewayClient
from hermes_gateway_client.models import (
    ApprovalRequestParams, ApprovalResult, MessageDeltaPayload, PingParams,
)


def setup(client: HermesGatewayClient) -> None:
    @client.handle("approval")
    async def approve(req: ApprovalRequestParams) -> ApprovalResult:
        return ApprovalResult(choice="deny")

    @client.on("message.delta")
    async def delta(event: MessageDeltaPayload) -> None:
        print(event.text or "", end="")


async def run(url: str, protocols: list[str]) -> None:
    async with HermesGatewayClient.connect(Connection(url, protocols), setup=setup) as client:
        pong = await client.ping(PingParams(), timeout=10)
        print(client.dialect, pong.pong)
```

Register server request handlers in `setup`. It runs after the client receives `gateway.ready` and before it calls `client.capabilities`. The client sends `server_requests` as a boolean, set to `true` when at least one handler is registered. The server's response is available as `client.capabilities`. To identify the client in a second capabilities call, pass `identity` to `connect`.

When the gateway advertises heartbeat support, the client sends `gateway.ping` every 15 seconds. It closes the connection after 45 seconds without a response.

`client.ready.session_authority` determines the dialect. For example, `client.approval.respond` takes `ApprovalRespondParams` in the legacy dialect and `CanonicalApprovalParams` in the canonical dialect. A method such as `session.events.since` is available as `client.session.events_since`. Use `await client.call(method, params)` for plugin RPCs.

`client.on(name)(handler)`, `client.handle(name)(handler)`, and `client.on_any(handler)` each return a function you can call to unsubscribe. An `on_any` handler receives the full event parameters, including `type`, `payload`, and an optional `session_id`. To consume known events as validated payloads, use `async for payload in client.events()`. The stream starts when iteration begins. Each event buffer holds up to `queue_size` events (256 by default). If event processing stalls for 30 seconds, the client closes the connection.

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
uv run pytest
uv run mypy hermes_gateway_client
uv run --extra codegen hermes-gateway-codegen
```

The generator uses Hermes commit `5db6268e3ecb67fc1ff5a0d9be905228612ec519` by default. To generate from another revision, pass `--version TAG_OR_SHA`. To use a downloaded contract, pass `--contract FILE` and its corresponding `--version`. Each generated file records the SHA-256 hash of the original contract bytes. [Pinned OpenRPC contract](https://github.com/NousResearch/hermes-agent/blob/5db6268e3ecb67fc1ff5a0d9be905228612ec519/apps/shared/src/gateway-contract.openrpc.json)

`hermes_gateway_client.testing.FakeGateway` provides a single in-memory connection for tests. Pass `fake.connection` and `transport_factory=fake.open` to `connect`. Use `await fake.receive()` to read the next frame sent by the client, including the handshake request. Use `fake.event`, `fake.request`, and `fake.respond` to send events, requests, and responses from the gateway.
