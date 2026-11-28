"""Connect to the Hermes gateway that runs on this machine."""

import asyncio
import json
from collections.abc import Sequence
from typing import Any

from .errors import GatewayConnectError
from .transport import Connection


async def attach(
    *, command: Sequence[str] = ("hermes",), start: bool = False
) -> Connection:
    """Mint a one-time connection through the Hermes CLI.

    Pass the function itself to connect(), so that every connection gets a fresh
    ticket. With start, Hermes launches the gateway if none is running, which can
    take longer than the default connect_timeout.
    """
    arguments = ["gateway", "attach", "--json", *(["--start"] if start else [])]
    try:
        process = await asyncio.create_subprocess_exec(
            *command,
            *arguments,
            stdin=asyncio.subprocess.DEVNULL,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.DEVNULL,
        )
    except OSError as exc:
        message = f"Cannot run {command[0]!r}; is Hermes installed and on PATH?"
        raise GatewayConnectError(message) from exc
    try:
        output, _ = await process.communicate()
    finally:
        if process.returncode is None:
            process.kill()
            await process.wait()
    return _connection(output)


def _connection(output: bytes) -> Connection:
    # The receipt carries the ticket, so errors never quote it.
    try:
        receipt: Any = json.loads(output)
    except ValueError:
        receipt = None
    if not isinstance(receipt, dict):
        message = (
            "Hermes did not answer with an attach receipt; it needs v0.23.1 or later"
        )
        raise GatewayConnectError(message)
    url, protocols = receipt.get("url"), receipt.get("protocols")
    if not isinstance(url, str) or not isinstance(protocols, list):
        message = f"Hermes offered no connection: {receipt.get('message')}"
        raise GatewayConnectError(message)
    return Connection(url, protocols)
