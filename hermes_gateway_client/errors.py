"""Gateway failures, distinguished by whether delivery is still possible."""

from typing import Any

from pydantic import ValidationError


class GatewayError(Exception):
    pass


class GatewayConnectError(GatewayError):
    pass


class GatewayNotSentError(GatewayError):
    pass


class GatewayDisconnectedError(GatewayError):
    pass


class GatewayTimeoutError(GatewayError):
    pass


class GatewayRPCError(GatewayError):
    def __init__(self, code: int, message: str, data: Any = None):
        self.code, self.message, self.data = code, message, data
        super().__init__(f"RPC error {code}: {message}")

    @property
    def method_not_found(self) -> bool:
        return self.code == -32601


class GatewayProtocolError(GatewayError):
    def __init__(
        self, message: str, frame: Any, validation_error: ValidationError | None = None
    ):
        self.frame = frame
        self.validation_error = validation_error
        super().__init__(message)
