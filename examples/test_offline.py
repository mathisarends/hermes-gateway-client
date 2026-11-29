"""Test an application against an in-memory gateway, without installing Hermes.

Usage: pytest examples/test_offline.py
"""

import asyncio

from hermes_gateway_client import HermesGatewayClient
from hermes_gateway_client.testing import FakeGateway


async def count_sessions(client: HermesGatewayClient) -> int:
    """Stand in for the application code under test."""
    return len((await client.session.list()).sessions)


async def test_counts_the_sessions_the_gateway_reports():
    gateway = FakeGateway()
    async with (
        asyncio.timeout(5),
        HermesGatewayClient.connect(
            gateway.connection, transport_factory=gateway.open
        ) as client,
    ):
        await gateway.receive()  # The handshake, which the fake answers itself.
        counting = asyncio.create_task(count_sessions(client))
        request = await gateway.receive()
        assert request["method"] == "session.list"
        gateway.respond(request["id"], {"sessions": [], "scope": "live"})
        assert await counting == 0
