"""Validation policies of the contract: requests are closed, incoming data is open."""

from typing import Any, TypeVar

from pydantic import BaseModel, ConfigDict, ValidationError

from .errors import GatewayProtocolError

Incoming = TypeVar("Incoming", bound=BaseModel)


class IncomingModel(BaseModel):
    """Data sent by the gateway, which may gain fields in newer revisions."""

    model_config = ConfigDict(extra="allow")


class RequestParams(BaseModel):
    """Data sent to the gateway, which rejects fields it does not know."""

    model_config = ConfigDict(extra="forbid")


def encode_model(model: type[BaseModel], value: BaseModel) -> Any:
    """Serialize an outgoing model after validating it against the closed schema."""
    if not isinstance(value, model):
        message = f"Expected {model.__name__}, got {type(value).__name__}"
        raise TypeError(message)
    data = value.model_dump(mode="json", by_alias=True, exclude_unset=True)
    # Nested model instances may have been constructed with permissive validation.
    return model.model_validate(data, extra="forbid", strict=True).model_dump(
        mode="json", by_alias=True, exclude_unset=True
    )


def incoming(model: type[Incoming], value: Any, frame: dict[str, Any]) -> Incoming:
    """Validate data from the gateway, keeping fields the contract does not name."""
    try:
        return model.model_validate(value, extra="allow", strict=True)
    except ValidationError as exc:
        message = f"Invalid {model.__name__}"
        raise GatewayProtocolError(message, frame, exc) from exc
