"""Read public parameter types from the freshly generated Pydantic declarations."""

import ast
from dataclasses import dataclass
from pathlib import Path

from .contract import Operation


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
class Method:
    """A generated method."""

    name: str
    function: str
    fields: tuple[Parameter, ...]
    params: str
    result: str
    summary: str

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


def method_signature(
    name: str,
    function: str,
    operation: Operation,
    models: dict[str, tuple[Parameter, ...]],
) -> Method:
    """Spread the request model of a method into keywords, the required ones first."""
    if operation.result is None:
        message = f"Method {name} declares no result"
        raise ValueError(message)
    fields = sorted(models[operation.params], key=lambda field: not field.required)
    return Method(
        name,
        function,
        tuple(fields),
        operation.params,
        operation.result,
        operation.summary,
    )
