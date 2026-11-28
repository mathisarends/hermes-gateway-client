"""Gateway failures, distinguished by whether delivery is still possible."""

from typing import Any

from pydantic import ValidationError

METHOD_NOT_FOUND = -32601
INTERNAL_ERROR = -32603


class GatewayError(Exception):
    """Any failure reported by this client."""


class GatewayConnectError(GatewayError):
    """Connection setup or the handshake failed."""


class GatewayNotSentError(GatewayError):
    """The connection was closed before the request was sent; a retry is safe."""


class GatewayDisconnectedError(GatewayError):
    """The connection closed with the request in flight; its outcome is unknown."""


class GatewayTimeoutError(GatewayError):
    """No response arrived before the deadline; the outcome is unknown."""


class GatewayRPCError(GatewayError):
    """The peer answered with a JSON-RPC error."""

    def __init__(self, code: int, message: str, data: Any = None) -> None:
        self.code = code
        self.message = message
        self.data = data
        super().__init__(f"RPC error {code}: {message}")

    @property
    def method_not_found(self) -> bool:
        """Whether the peer does not implement the called method."""
        return self.code == METHOD_NOT_FOUND


class GatewayProtocolError(GatewayError):
    """A received frame violates JSON-RPC or the gateway contract."""

    def __init__(
        self, message: str, frame: Any, validation_error: ValidationError | None = None
    ) -> None:
        self.frame = frame
        self.validation_error = validation_error
        super().__init__(message)
