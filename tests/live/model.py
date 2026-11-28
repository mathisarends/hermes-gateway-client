"""A loopback model whose replies depend only on the conversation."""

import json
import re
from collections.abc import Iterator
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

MODEL = "loopback"
_USAGE = {"prompt_tokens": 5, "completion_tokens": 2, "total_tokens": 7}


def _text(content: Any) -> str:
    if isinstance(content, list):
        return " ".join(str(part.get("text", "")) for part in content)
    return str(content)


def _tool_call(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    function = {"name": name, "arguments": json.dumps(arguments)}
    call = {"index": 0, "id": "call_1", "type": "function", "function": function}
    return {"tool_calls": [call]}


def _reply(messages: list[dict[str, Any]]) -> dict[str, Any]:
    last = messages[-1]
    text = _text(last.get("content"))
    if last["role"] == "tool":
        # Echo the outcome, so that a test can read it from the turn's result.
        return {"content": f"The tool answered: {text[:800]}"}
    if target := re.search(r"delete (\S+)", text):
        return _tool_call("terminal", {"command": f"rm -rf ./{target[1]}"})
    if "ask me" in text:
        questions = [{"question": "Which colour?", "choices": ["teal", "plum"]}]
        return _tool_call("clarify", {"questions": questions})
    return {"content": "Hello from the model"}


def _chunks(delta: dict[str, Any]) -> Iterator[dict[str, Any]]:
    yield {"delta": {"role": "assistant", **delta}, "finish_reason": None}
    finish = "tool_calls" if "tool_calls" in delta else "stop"
    yield {"delta": {}, "finish_reason": finish}


class _Handler(BaseHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:  # noqa: A002 -- as inherited
        """Keep the test output free of access logs."""

    def do_GET(self) -> None:
        self._json({"object": "list", "data": [{"id": MODEL, "object": "model"}]})

    def do_POST(self) -> None:
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        base = {"id": "reply", "created": 1, "model": MODEL}
        reply = _reply(body["messages"]) if body.get("tools") else {"content": "Title"}
        if not body.get("stream"):
            choice = {
                "index": 0,
                "message": {"role": "assistant", **reply},
                "finish_reason": "stop",
            }
            complete = {"object": "chat.completion", "choices": [choice]}
            self._json({**base, **complete, "usage": _USAGE})
            return
        self._start("text/event-stream")
        for chunk in _chunks(reply):
            frame = {**base, "object": "chat.completion.chunk", "usage": None}
            frame["choices"] = [{"index": 0, **chunk}]
            if chunk["finish_reason"]:
                frame["usage"] = _USAGE
            self.wfile.write(f"data: {json.dumps(frame)}\n\n".encode())
        self.wfile.write(b"data: [DONE]\n\n")

    def _json(self, payload: dict[str, Any]) -> None:
        self._start("application/json")
        self.wfile.write(json.dumps(payload).encode())

    def _start(self, content_type: str) -> None:
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.end_headers()


def loopback_model() -> ThreadingHTTPServer:
    """Create the model's server on a free port of the loopback interface."""
    return ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
