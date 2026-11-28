"""Describe how the gateway contract of one Hermes revision differs from another."""

import json
from typing import Any

_SECTIONS = {
    "methods": "Methods",
    "x-canonical-methods": "Canonical methods",
    "x-server-requests": "Server requests",
    "x-notifications": "Events",
}
_PREFIX = "#/components/schemas/"
# Wording that does not change what travels over the wire.
_PROSE = frozenset({"description", "title"})


def contract_changes(before: bytes, after: bytes) -> list[str]:
    """List the differences as Markdown; empty when the wire contract is the same."""
    old, new = json.loads(before), json.loads(after)
    report: list[str] = []
    for section, heading in _SECTIONS.items():
        lines = _section_changes(_operations(old, section), _operations(new, section))
        if lines:
            report += [f"### {heading}", "", *lines, ""]
    return report


def _operations(contract: dict, section: str) -> dict[str, dict[str, Any]]:
    schemas = contract["components"]["schemas"]
    operations = {}
    for method in contract.get(section, []):
        result = method.get("result")
        operations[method["name"]] = {
            "params": _expand(method["params"][0]["schema"], schemas, ()),
            "result": _expand(result["schema"], schemas, ()) if result else None,
        }
    return operations


def _expand(node: Any, schemas: dict, parents: tuple[str, ...]) -> Any:
    """Inline references, so that a change to a shared schema reaches its users."""
    if isinstance(node, list):
        return [_expand(item, schemas, parents) for item in node]
    if not isinstance(node, dict):
        return node
    target = node.get("$ref")
    if isinstance(target, str):
        name = target.removeprefix(_PREFIX)
        if name in parents:
            return {"$ref": name}
        return _expand(schemas[name], schemas, (*parents, name))
    return {
        key: {name: _expand(field, schemas, parents) for name, field in value.items()}
        if key == "properties"
        else _expand(value, schemas, parents)
        for key, value in node.items()
        if key not in _PROSE
    }


def _section_changes(old: dict[str, Any], new: dict[str, Any]) -> list[str]:
    lines = [f"- removed `{name}`" for name in sorted(old.keys() - new.keys())]
    lines += [f"- added `{name}`" for name in sorted(new.keys() - old.keys())]
    for name in sorted(old.keys() & new.keys()):
        details = [
            f"{part} ({_field_changes(old[name][part], new[name][part])})"
            for part in ("params", "result")
            if _canonical(old[name][part]) != _canonical(new[name][part])
        ]
        if details:
            lines.append(f"- changed `{name}`: {', '.join(details)}")
    return lines


def _field_changes(old: Any, new: Any) -> str:
    before = old.get("properties", {}) if isinstance(old, dict) else {}
    after = new.get("properties", {}) if isinstance(new, dict) else {}
    changes = [f"-{name}" for name in sorted(before.keys() - after.keys())]
    changes += [f"+{name}" for name in sorted(after.keys() - before.keys())]
    changes += [
        f"~{name}"
        for name in sorted(before.keys() & after.keys())
        if _canonical(before[name]) != _canonical(after[name])
    ]
    return " ".join(changes) or "constraints"


def _canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True)
