# hermes-gateway-client

Inoffizieller asynchroner Python-Client für das WebSocket-Gateway von Hermes Agent. Methoden, Events und Server-Requests sind aus dem OpenRPC-Contract generiert. Das Paket benötigt Python ab 3.11, Pydantic v2 und `websockets`. Für die Installation aus diesem Checkout genügt `pip install .`.

## Verbindung und Handler

Der Aufrufer übergibt die URL und die Subprotokolle aus `hermes gateway attach --json`. Jeder Verbindungsversuch benötigt ein frisches Ticket.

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

`setup` läuft nach `gateway.ready` und vor `client.capabilities`. Registriere Server-Request-Handler dort. Das Wire-Feld `server_requests` akzeptiert einen Boolean. Der Client sendet `true`, sobald mindestens ein Handler registriert ist. Die Antwort des Servers steht in `client.capabilities`. Für eine zweite Anmeldung der Client-Identität akzeptiert `connect` das Argument `identity`. Bei angekündigtem Heartbeat sendet der Client alle 15 Sekunden `gateway.ping`. Die Frist für eine Antwort beträgt 45 Sekunden.

`client.ready.session_authority` bestimmt den Dialekt. Beispielsweise verlangt `client.approval.respond` im Legacy-Dialekt `ApprovalRespondParams` und im Canonical-Dialekt `CanonicalApprovalParams`. Mehrteilige Methodennamen wie `session.events.since` werden zu `client.session.events_since`. Plugin-RPCs sind über `await client.call(method, params)` erreichbar.

`client.on(name)(handler)`, `client.handle(name)(handler)` und `client.on_any(handler)` liefern eine Abmeldefunktion. `on_any` erhält die Event-Parameter inklusive `type`, `payload` und optionaler `session_id`. Ein `async for payload in client.events()` liefert die validierten Payloads bekannter Events ab Beginn der Iteration. `queue_size` begrenzt die Event-Puffer (Standard 256). Bleibt die Verarbeitung eines Events 30 Sekunden hängen, schließt der Client die Verbindung.

## Fehler und Wiederholung

| Ausnahme | Bedeutung |
| --- | --- |
| `GatewayConnectError` | Verbindungsaufbau oder Handshake fehlgeschlagen. |
| `GatewayNotSentError` | Die Verbindung war vor dem Senden geschlossen. Ein erneuter Aufruf ist sicher. |
| `GatewayDisconnectedError` | Die Verbindung brach während des Aufrufs ab. Das Ergebnis ist unbekannt. |
| `GatewayTimeoutError` | Die Aufruffrist ist abgelaufen. Standard sind 30 Sekunden. Das Ergebnis ist unbekannt. |
| `GatewayRPCError` | JSON-RPC-Fehler mit `code`, `message` und `data`. |
| `GatewayProtocolError` | Ungültiger Frame. Bei einer Modellverletzung enthält `validation_error` den Pydantic-Fehler und `frame` das empfangene Frame. |

Bei unbekanntem Ergebnis sollte nur ein idempotenter Aufruf wiederholt werden. Über `on_error` kann ein synchroner Callback Fehler aus Event-Verarbeitung, Server-Request-Handlern und Hintergrundaufgaben beobachten.

## Entwicklung

```console
uv run pytest
uv run mypy hermes_gateway_client
uv run --extra codegen hermes-gateway-codegen
```

Der Generator ist auf den Hermes-Commit `5db6268e3ecb67fc1ff5a0d9be905228612ec519` festgelegt. Für Updates akzeptiert er `--version TAG_ODER_SHA`. Eine bereits heruntergeladene Contract-Datei kann mit `--contract DATEI` und der zugehörigen Version übergeben werden. Die generierten Dateien enthalten den SHA-256 des unveränderten Contract-Inhalts. [OpenRPC-Contract](https://github.com/NousResearch/hermes-agent/blob/5db6268e3ecb67fc1ff5a0d9be905228612ec519/apps/shared/src/gateway-contract.openrpc.json)

Für Tests ohne Netzwerk liefert `hermes_gateway_client.testing.FakeGateway` eine einzelne Verbindung. Übergib `fake.connection` und `transport_factory=fake.open` an `connect`. `await fake.receive()` liest das nächste vom Client gesendete Frame, einschließlich Handshake. Über `fake.event`, `fake.request` und `fake.respond` lässt sich die Gegenseite steuern.
