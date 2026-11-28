"""Read public parameter types from the freshly generated Pydantic declarations."""

import ast
from collections import defaultdict
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path

from .contract import Operation


class ExecutorCall(StrEnum):
    """The executor entry point that matches a method's availability per dialect."""

    ANY_DIALECT = "call"
    CANONICAL_ONLY = "call_canonical"
    PER_DIALECT = "call_negotiated"


@dataclass(frozen=True)
class Parameter:
    """One keyword of a generated method."""

    name: str
    types: tuple[str, ...]
    required: bool

    @property
    def annotation(self) -> str:
        """The keyword's type, with the omission sentinel for optional fields."""
        types = list(self.types)
        if not self.required and "Any" not in types:
            types.append("MISSING")
        return " | ".join(types)

    @property
    def dependencies(self) -> set[str]:
        """Every name the annotation refers to."""
        expression = ast.parse(self.annotation, mode="eval")
        return {node.id for node in ast.walk(expression) if isinstance(node, ast.Name)}


@dataclass(frozen=True)
class Contract:
    """The request and result model of a method in one dialect."""

    params: str
    result: str


@dataclass(frozen=True)
class Signature:
    """The keywords and result of a method in one dialect."""

    fields: tuple[Parameter, ...]
    result: str


@dataclass(frozen=True)
class Method:
    """A generated method, merged from the dialects that define it."""

    name: str
    function: str
    fields: tuple[Parameter, ...]
    contracts: tuple[Contract, ...]
    executor_call: ExecutorCall
    overloads: tuple[Signature, ...]
    summary: str

    @property
    def results(self) -> tuple[str, ...]:
        """The distinct result models across dialects."""
        return tuple(dict.fromkeys(contract.result for contract in self.contracts))

    @property
    def models(self) -> set[str]:
        """Every request and result model the method names."""
        return {
            model
            for contract in self.contracts
            for model in (contract.params, contract.result)
        }

    @property
    def timeout_name(self) -> str:
        """The client deadline keyword, renamed when the gateway takes a timeout."""
        taken = any(field.name == "timeout" for field in self.fields)
        return "rpc_timeout" if taken else "timeout"


def _types(node: ast.expr) -> tuple[str, ...]:
    if (
        isinstance(node, ast.Subscript)
        and ast.unparse(node.value) == "Annotated"
        and isinstance(node.slice, ast.Tuple)
    ):
        return _types(node.slice.elts[0])
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.BitOr):
        return _types(node.left) + _types(node.right)
    return () if ast.unparse(node) == "MISSING" else (ast.unparse(node),)


def parameter_fields(tree: Path, models: set[str]) -> dict[str, tuple[Parameter, ...]]:
    """Map each request model to the keywords its fields become."""
    fields = {}
    for path in sorted((tree / "domains").rglob("models.py")):
        for cls in ast.parse(path.read_text(encoding="utf-8")).body:
            if not isinstance(cls, ast.ClassDef) or cls.name not in models:
                continue
            fields[cls.name] = tuple(
                Parameter(
                    field.target.id, _types(field.annotation), field.value is None
                )
                for field in cls.body
                if isinstance(field, ast.AnnAssign)
                and isinstance(field.target, ast.Name)
            )
    return fields


def _contract(name: str, operation: Operation) -> Contract:
    if operation.result is None:
        message = f"Method {name} declares no result"
        raise ValueError(message)
    return Contract(operation.params, operation.result)


def _dispatch(
    name: str, legacy: Operation | None, canonical: Operation | None
) -> tuple[ExecutorCall, tuple[Contract, ...]]:
    if legacy is None and canonical is None:
        message = f"Method {name} is defined by no dialect"
        raise ValueError(message)
    if legacy is None and canonical is not None:
        return ExecutorCall.CANONICAL_ONLY, (_contract(name, canonical),)
    if legacy is not None and canonical is not None:
        contracts = (_contract(name, legacy), _contract(name, canonical))
        if contracts[0] != contracts[1]:
            return ExecutorCall.PER_DIALECT, contracts
    # A canonical gateway also serves every legacy method it does not redefine.
    if legacy is None:
        message = f"Method {name} has no legacy schema"
        raise ValueError(message)
    return ExecutorCall.ANY_DIALECT, (_contract(name, legacy),)


def _merge(groups: list[tuple[Parameter, ...]]) -> tuple[Parameter, ...]:
    by_name: dict[str, list[Parameter]] = defaultdict(list)
    for fields in groups:
        for field in fields:
            by_name[field.name].append(field)
    merged = [
        Parameter(
            key,
            tuple(dict.fromkeys(t for field in occurrences for t in field.types)),
            len(occurrences) == len(groups) and all(f.required for f in occurrences),
        )
        for key, occurrences in by_name.items()
    ]
    return tuple(sorted(merged, key=lambda field: not field.required))


def _overloads(
    contracts: tuple[Contract, ...], groups: list[tuple[Parameter, ...]]
) -> tuple[Signature, ...]:
    names = [{field.name for field in fields} for fields in groups]
    exclusive = any(
        field.required and any(field.name not in other for other in names)
        for fields in groups
        for field in fields
    )
    if not exclusive:
        return ()
    # At least one required keyword is absent from the other dialect's schema.
    return tuple(
        Signature(fields, contract.result)
        for fields, contract in zip(groups, contracts, strict=True)
    )


def method_signature(
    name: str,
    function: str,
    variants: tuple[Operation | None, Operation | None],
    models: dict[str, tuple[Parameter, ...]],
) -> Method:
    """Merge the legacy and canonical definition of a method into one signature."""
    legacy, canonical = variants
    executor_call, contracts = _dispatch(name, legacy, canonical)
    groups = [models[contract.params] for contract in contracts]
    summary = next(op.summary for op in variants if op is not None)
    return Method(
        name,
        function,
        _merge(groups),
        contracts,
        executor_call,
        _overloads(contracts, groups),
        summary,
    )
