"""Validation policies shared by the gateway's contract models."""

from pydantic import BaseModel, ConfigDict


class IncomingModel(BaseModel):
    model_config = ConfigDict(extra="allow")


class RequestParams(BaseModel):
    model_config = ConfigDict(extra="forbid")
