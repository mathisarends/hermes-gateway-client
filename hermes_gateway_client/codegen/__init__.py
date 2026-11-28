"""Generate the typed bindings from the Hermes OpenRPC contract."""

from .cli import main
from .generator import generate

__all__ = ["generate", "main"]
