"""Read public parameter types from the freshly generated Pydantic declarations."""

import ast
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

from .contract import Operation


@dataclass(frozen=True)
class Parameter:
    name: str
    types: tuple[str, ...]
    required: bool

    @property
    def annotation(self) -> str:
        types = list(self.types)
        if not self.required and "Any" not in types:
            types.append("MISSING")
        return " | ".join(types)

    @property
    def dependencies(self) -> set[str]:
        return {
            node.id
            for node in ast.walk(ast.parse(self.annotation, mode="eval"))
            if isinstance(node, ast.Name)
        }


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


def parameter_fields(tree: Path, models: set[str]) -> dict[str, list[Parameter]]:
    fields = {}
    for path in sorted((tree / "domains").rglob("models.py")):
        for cls in ast.parse(path.read_text(encoding="utf-8")).body:
            if not isinstance(cls, ast.ClassDef) or cls.name not in models:
                continue
            fields[cls.name] = [
                Parameter(
                    field.target.id, _types(field.annotation), field.value is None
                )
                for field in cls.body
                if isinstance(field, ast.AnnAssign)
                and isinstance(field.target, ast.Name)
            ]
    return fields


@dataclass(frozen=True)
class Signature:
    fields: list[Parameter]
    result: str


@dataclass(frozen=True)
class Method:
    name: str
    function: str
    fields: list[Parameter]
    params: list[str]
    results: list[str]
    overloads: list[Signature]
    summary: str

    @property
    def timeout_name(self) -> str:
        return (
            "rpc_timeout"
            if any(field.name == "timeout" for field in self.fields)
            else "timeout"
        )


def method_signature(
    name: str,
    function: str,
    variants: list[Operation],
    models: dict[str, list[Parameter]],
) -> Method:
    groups = [models[op.params] for op in variants]
    results = list(dict.fromkeys(op.result for op in variants if op.result))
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
    overloads = []
    if len(groups) == 2 and any(
        f.required and f.name not in {other.name for other in groups[1 - i]}
        for i, fields in enumerate(groups)
        for f in fields
    ):
        # At least one required keyword is absent from the other dialect's schema.
        for fields, variant in zip(groups, variants, strict=True):
            assert variant.result is not None
            overloads.append(Signature(fields, variant.result))
    return Method(
        name,
        function,
        sorted(merged, key=lambda f: not f.required),
        list(dict.fromkeys(op.params for op in variants)),
        results,
        overloads,
        variants[0].summary,
    )
