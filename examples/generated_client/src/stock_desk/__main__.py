"""Ask Hermes about a stock, using the client generated into this package."""

import asyncio
import sys

from stock_desk.hermes import HermesGatewayClient, attach
from stock_desk.hermes.contract import HERMES_VERSION


async def ask(symbol: str) -> None:
    async with HermesGatewayClient.connect(attach) as client:
        session = await client.sessions.create()
        async with session.prompt(f"How is {symbol} doing?") as turn:
            async for _ in turn:
                pass
        print(f"{turn.result.text} (client for Hermes {HERMES_VERSION})")


if __name__ == "__main__":
    asyncio.run(ask(sys.argv[1]))
