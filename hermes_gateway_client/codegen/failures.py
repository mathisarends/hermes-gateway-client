"""Failures the command line reports without a traceback."""


class CodegenError(Exception):
    """The generator cannot produce or read a client."""


class UnsupportedContractError(CodegenError):
    """The contract lacks a part of the gateway the client runtime depends on."""
