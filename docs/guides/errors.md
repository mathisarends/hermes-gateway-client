# Errors and retries

| Exception | Meaning |
| --- | --- |
| `GatewayConnectError` | Connection setup or the handshake failed. |
| `GatewayNotSentError` | The connection was already closed when the client tried to send the request. It is safe to retry. |
| `GatewayDisconnectedError` | The connection closed while the request was in flight. The outcome is unknown. |
| `GatewayTimeoutError` | The request timed out. The default timeout is 30 seconds. The outcome is unknown. |
| `GatewayRPCError` | The server returned a JSON-RPC error with `code`, `message`, and `data`. |
| `GatewayProtocolError` | The client received an invalid frame. For model validation failures, `validation_error` holds the Pydantic error and `frame` holds the received frame. |

If the outcome is unknown, retry only idempotent requests. The client reports background failures through the exception handler of the running asyncio event loop.
