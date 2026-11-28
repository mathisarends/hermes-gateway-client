import json
import sys

import pytest

from hermes_gateway_client import GatewayConnectError, attach

TICKET = "hermes-gateway-ticket.secret"


def hermes(receipt):
    """Stand in for the Hermes CLI, checking how it is invoked."""
    program = (
        "import sys; assert sys.argv[1:4] == ['gateway', 'attach', '--json'];"
        f"print({receipt!r} if sys.argv[4:] in ([], ['--start']) else '')"
    )
    return (sys.executable, "-c", program)


@pytest.mark.parametrize("start", [True, False])
async def test_attach_connects_to_the_endpoint_hermes_offers(start):
    protocols = ["hermes-gateway-v1", TICKET]
    receipt = json.dumps({"url": "ws://127.0.0.1:1/api/ws", "protocols": protocols})
    connection = await attach(command=hermes(receipt), start=start)
    assert connection.url == "ws://127.0.0.1:1/api/ws"
    assert connection.protocols == protocols
    assert TICKET not in repr(connection)


@pytest.mark.parametrize(
    ("receipt", "reason"),
    [
        (json.dumps({"message": "gateway absent: not ready"}), "gateway absent"),
        (json.dumps({"url": None, "protocols": [TICKET]}), "offered no connection"),
        (f"not json {TICKET}", "did not answer"),
    ],
)
async def test_attach_explains_a_refusal_without_leaking_the_ticket(receipt, reason):
    with pytest.raises(GatewayConnectError, match=reason) as refusal:
        await attach(command=hermes(receipt))
    assert TICKET not in str(refusal.value)


async def test_attach_reports_a_missing_hermes():
    with pytest.raises(GatewayConnectError, match="is Hermes installed"):
        await attach(command=("hermes-is-not-installed",))
