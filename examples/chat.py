"""Ask the Hermes gateway on this machine a question and stream its answer.

Usage: python examples/chat.py "How is AAPL doing?"
"""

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
