"""Validation policies shared by the gateway's contract models."""

from typing import Any, Self

from pydantic import BaseModel, ConfigDict

from ._compat import MISSING


class IncomingModel(BaseModel):
    model_config = ConfigDict(extra="allow")


class RequestParams(BaseModel):
    model_config = ConfigDict(extra="forbid")

    @classmethod
    def from_fields(cls, **fields: Any) -> Self:
        """Validate supplied keywords while preserving the model's field defaults."""
        supplied = {
            name: value for name, value in fields.items() if value is not MISSING
        }
        return cls.model_validate(supplied, extra="forbid", strict=True, by_name=True)
