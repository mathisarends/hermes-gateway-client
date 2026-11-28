"""Keep schema discriminator values named and visible in the generated SDK."""

import ast
import re
from collections import defaultdict
from collections.abc import Iterator

_TAG_FIELDS = frozenset({"type", "kind", "tag", "mode"})
# Contract variants that belong to the same tagged union share one enum.
_TAG_TYPES = {
    "AccountOwner": "OwnerType",
    "SessionOwner": "OwnerType",
    "ConnectorChange": "ConnectorChangeType",
    "ToolsChange": "ConnectorChangeType",
    "WaitBarrierTarget": "WaitBarrierType",
    "WaitBarrierUntil": "WaitBarrierType",
    "ConnectorPolicyAllowBody": "ConnectorPolicyMode",
    "ConnectorPolicyDenyBody": "ConnectorPolicyMode",
    "ConnectorPolicyDenyAllBody": "ConnectorPolicyMode",
    "ConnectorPolicyUnrestrictedBody": "ConnectorPolicyMode",
    "ConnectorPolicyEffectiveAllow": "ConnectorPolicyMode",
    "ConnectorPolicyEffectiveDeny": "ConnectorPolicyMode",
    "ConnectorPolicyEffectiveDenyAll": "ConnectorPolicyMode",
    "ConnectorPolicyEffectiveUnrestricted": "ConnectorPolicyMode",
}


def _tag_fields(tree: ast.Module) -> Iterator[tuple[str, ast.AnnAssign, str]]:
    """Yield the owning class, declaration and name of every candidate field."""
    for cls in tree.body:
        if not isinstance(cls, ast.ClassDef):
            continue
        for field in cls.body:
            if (
                isinstance(field, ast.AnnAssign)
                and isinstance(field.target, ast.Name)
                and field.target.id in _TAG_FIELDS
            ):
                yield cls.name, field, field.target.id


def _values(literal: ast.Subscript) -> list[ast.expr]:
    if isinstance(literal.slice, ast.Tuple):
        return list(literal.slice.elts)
    return [literal.slice]


def _tag_literal(owner: str, annotation: ast.expr) -> ast.Subscript | None:
    """Find the Literal of string values that discriminates the owning class."""
    literal = next(
        (
            node
            for node in ast.walk(annotation)
            if isinstance(node, ast.Subscript)
            and isinstance(node.value, ast.Name)
            and node.value.id == "Literal"
        ),
        None,
    )
    if literal is None:
        return None
    # Multi-value options are discriminators only in explicitly known variants.
    if isinstance(literal.slice, ast.Tuple) and owner not in _TAG_TYPES:
        return None
    if not all(
        isinstance(value, ast.Constant) and isinstance(value.value, str)
        for value in _values(literal)
    ):
        return None
    return literal


def _use_members(
    field: ast.AnnAssign, literal: ast.Subscript, enum: str, members: dict[str, str]
) -> None:
    """Replace the literal's wire values with members, recording each one."""
    for value in _values(literal):
        wire = ast.literal_eval(value)
        member = re.sub(r"\W", "_", wire).upper()
        if not member.isidentifier() or members.get(member, wire) != wire:
            message = f"Invalid or ambiguous {enum} member for {wire!r}"
            raise ValueError(message)
        members[member] = wire
        tag = ast.Attribute(
            value=ast.Name(id=enum, ctx=ast.Load()), attr=member, ctx=ast.Load()
        )
        if isinstance(literal.slice, ast.Tuple):
            literal.slice.elts[literal.slice.elts.index(value)] = tag
        else:
            literal.slice = tag
        if isinstance(field.value, ast.Constant) and field.value.value == wire:
            field.value = tag


def _declarations(enums: dict[str, dict[str, str]]) -> list[str]:
    declarations = ["from enum import StrEnum", ""]
    for enum, members in enums.items():
        declarations.append(f"class {enum}(StrEnum):")
        declarations.extend(
            f"    {member} = {wire!r}" for member, wire in sorted(members.items())
        )
        declarations.append("")
    return declarations


def name_tags(source: str) -> tuple[str, list[str]]:
    """Declare an enum per discriminator and return the source with its names."""
    tree = ast.parse(source)
    lines = source.splitlines()
    enums: dict[str, dict[str, str]] = defaultdict(dict)
    replacements = []
    for owner, field, name in _tag_fields(tree):
        literal = _tag_literal(owner, field.annotation)
        if literal is None:
            continue
        enum = _TAG_TYPES.get(owner, owner.removesuffix("Payload") + name.title())
        _use_members(field, literal, enum, enums[enum])
        replacements.append(
            (field.lineno - 1, field.end_lineno, "    " + ast.unparse(field))
        )
    if not enums:
        return source, []
    for start, end, definition in reversed(replacements):
        lines[start:end] = [definition]
    offset = (
        next(node.lineno for node in tree.body if isinstance(node, ast.ClassDef)) - 1
    )
    lines[offset:offset] = _declarations(enums)
    return "\n".join(lines) + "\n", sorted(enums)
