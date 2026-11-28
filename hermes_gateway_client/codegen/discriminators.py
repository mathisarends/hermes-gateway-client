"""Keep schema discriminator values named and visible in the generated SDK."""

import ast
import re
from collections import defaultdict

# Contract variants that belong to the same tagged union share one enum.
TAG_TYPES = {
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


def name_tags(source: str) -> tuple[str, list[str]]:
    tree = ast.parse(source)
    lines = source.splitlines()
    enums: dict[str, dict[str, str]] = defaultdict(dict)
    replacements = []
    for cls in tree.body:
        if not isinstance(cls, ast.ClassDef):
            continue
        for field in cls.body:
            if not isinstance(field, ast.AnnAssign) or not isinstance(
                field.target, ast.Name
            ):
                continue
            if field.target.id not in {"type", "kind", "tag", "mode"}:
                continue
            literal = next(
                (
                    node
                    for node in ast.walk(field.annotation)
                    if isinstance(node, ast.Subscript)
                    and isinstance(node.value, ast.Name)
                    and node.value.id == "Literal"
                ),
                None,
            )
            if literal is None:
                continue
            # Multi-value options are discriminators only in explicitly known variants.
            if isinstance(literal.slice, ast.Tuple) and cls.name not in TAG_TYPES:
                continue
            values = (
                literal.slice.elts
                if isinstance(literal.slice, ast.Tuple)
                else [literal.slice]
            )
            if not all(
                isinstance(v, ast.Constant) and isinstance(v.value, str) for v in values
            ):
                continue
            enum = TAG_TYPES.get(
                cls.name, cls.name.removesuffix("Payload") + field.target.id.title()
            )
            for value in values:
                wire = ast.literal_eval(value)
                member = re.sub(r"\W", "_", wire).upper()
                if not member.isidentifier() or (
                    member in enums[enum] and enums[enum][member] != wire
                ):
                    raise ValueError(f"Invalid or ambiguous {enum} member for {wire!r}")
                enums[enum][member] = wire
                tag = ast.Attribute(
                    value=ast.Name(id=enum, ctx=ast.Load()), attr=member, ctx=ast.Load()
                )
                if isinstance(literal.slice, ast.Tuple):
                    literal.slice.elts[literal.slice.elts.index(value)] = tag
                else:
                    literal.slice = tag
                if isinstance(field.value, ast.Constant) and field.value.value == wire:
                    field.value = tag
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
    declarations = ["from enum import StrEnum", ""]
    for enum, members in enums.items():
        declarations.append(f"class {enum}(StrEnum):")
        declarations.extend(
            f"    {member} = {wire!r}" for member, wire in sorted(members.items())
        )
        declarations.append("")
    lines[offset:offset] = declarations
    return "\n".join(lines) + "\n", sorted(enums)
