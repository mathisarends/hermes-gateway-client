"""Unofficial async Python client for the Hermes gateway."""

from typing import TYPE_CHECKING

from .errors import (
    GatewayConnectError,
    GatewayDisconnectedError,
    GatewayError,
    GatewayNotSentError,
    GatewayProtocolError,
    GatewayRPCError,
    GatewayTimeoutError,
)
from .transport import Connection

if TYPE_CHECKING:
    from .client import HermesGatewayClient


def __getattr__(name: str) -> type:
    # The generator entry point must work even before the contract bindings exist.
    if name == "HermesGatewayClient":
        from .client import HermesGatewayClient

        return HermesGatewayClient
    raise AttributeError(name)


__all__ = [
    "Connection",
    "HermesGatewayClient",
    "GatewayError",
    "GatewayConnectError",
    "GatewayDisconnectedError",
    "GatewayNotSentError",
    "GatewayProtocolError",
    "GatewayRPCError",
    "GatewayTimeoutError",
]
