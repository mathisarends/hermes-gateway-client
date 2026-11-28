"""Decide about commands and answer questions while the agent works.

Usage: python examples/approvals.py once|deny "Clean up the build directory"
"""

import asyncio
import sys
from pathlib import Path

from hermes_gateway_client import HermesGatewayClient, attach
from hermes_gateway_client.events import ApprovalRequest, ClarifyRequest
from hermes_gateway_client.events.requests import ApprovalChoice


async def work(task: str, decision: ApprovalChoice) -> None:
    async with HermesGatewayClient.connect(attach) as client:
        session = await client.sessions.create(cwd=str(Path.cwd()))
        async with session.prompt(task) as turn:
            async for event in turn:
                match event:
                    case ApprovalRequest(payload=request):
                        print(f"{decision}: {request.command}")
                        await event.respond(decision)
                    case ClarifyRequest(payload=request):
                        # Pick the first choice of every question.
                        answers = {
                            question.qid: (question.choices or ["yes"])[0]
                            for question in request.questions
                        }
                        print(f"answers: {list(answers.values())}")
                        await event.respond(answers=answers)
        print(turn.result.text)


if __name__ == "__main__":
    asyncio.run(work(sys.argv[2], "once" if sys.argv[1] == "once" else "deny"))
