"""Call typed gateway methods directly and handle the ones a gateway lacks.

Usage: python examples/rpc.py
"""

import asyncio

from hermes_gateway_client import GatewayRPCError, HermesGatewayClient, attach


async def inspect() -> None:
    async with HermesGatewayClient.connect(attach) as client:
        print(f"gateway: {(await client.runtime.describe()).instance_id}")
        print(f"alive: {(await client.ping()).pong}")

        session = await client.sessions.create()
        listed = await client.session.list(limit=5)
        print(f"sessions: {len(listed.sessions)}")
        print(f"session: {session.session_id}")

        # The contract covers every Hermes host, so a gateway may lack a method.
        try:
            await client.agents.list()
        except GatewayRPCError as exc:
            if not exc.method_not_found:
                raise
            print("agents.list: not available on this gateway")

        # Methods of plugins are not part of the contract: send them untyped.
        print(f"raw ping: {await client.call_untyped('gateway.ping', {})}")


if __name__ == "__main__":
    asyncio.run(inspect())
