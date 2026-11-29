"""Read the OpenRPC method tables and prepare JSON Schema for model generation."""

import json
import keyword
import re
from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass
from typing import Any

_PREFIX = "#/components/schemas/"
METHODS = "methods"
CANONICAL_METHODS = "x-canonical-methods"
_SECTIONS = {
    "METHODS": METHODS,
    "SERVER_REQUESTS": "x-server-requests",
    "NOTIFICATIONS": "x-notifications",
}
_SERVER_REQUESTS = "x-server-requests"
_NESTED_SCHEMA_KEYS = frozenset({"$ref", "oneOf", "allOf", "items", "properties"})
_SIMPLE_BRANCH_KEYS = frozenset({"type", "enum", "const"})


@dataclass(frozen=True)
class Operation:
    """The models and summary of a method, server request or notification."""

    params: str
    result: str | None
    summary: str


Table = dict[str, Operation]


def operations(contract: dict, section: str) -> list[dict]:
    """List the entries of a section as a gateway with a session authority serves them.

    The contract also describes hosts without one, which the client does not connect
    to. Where such a host takes another schema, only the authority's entry is listed.
    """
    entries = {entry["name"]: entry for entry in contract.get(section, [])}
    if section == METHODS:
        overrides = contract.get(CANONICAL_METHODS, [])
        entries.update({entry["name"]: entry for entry in overrides})
    return list(entries.values())


def models_module(owner: str) -> str:
    """Name the module that holds the models owned by a namespace."""
    if owner == "shared":
        return "hermes_gateway_client.domains.models"
    return f"hermes_gateway_client.domains.{owner}.models"


def identifier(name: str) -> str:
    """Turn a wire name into a Python identifier."""
    name = name.replace(".", "_")
    return name + "_" if keyword.iskeyword(name) else name


def title(name: str) -> str:
    """Turn a wire name into a class name."""
    return "".join(part.capitalize() for part in re.split("[._]", name))


def _references(node: Any) -> set[str]:
    if isinstance(node, list):
        return set().union(*(_references(item) for item in node))
    if isinstance(node, dict):
        names = set().union(*(_references(value) for value in node.values()))
        if "$ref" in node:
            names.add(node["$ref"].removeprefix(_PREFIX))
        return names
    return set()


def _reachable(roots: set[str], references: dict[str, set[str]]) -> set[str]:
    found = roots.copy()
    pending = list(roots)
    while pending:
        children = references[pending.pop()] - found
        pending.extend(children)
        found.update(children)
    return found


def _rewrite(node: Any, schemas: dict, modules: dict[str, str]) -> Any:
    if isinstance(node, str) and node.startswith(_PREFIX):
        # Discriminator mappings also carry schema references.
        name = node.removeprefix(_PREFIX)
        return f"#/$defs/{modules[name]}.{name}"
    if isinstance(node, list):
        return [_rewrite(item, schemas, modules) for item in node]
    if not isinstance(node, dict):
        return node
    result = {key: _rewrite(value, schemas, modules) for key, value in node.items()}
    if "$ref" in node:
        name = node["$ref"].removeprefix(_PREFIX)
        if "enum" in schemas[name]:
            del result["$ref"]
            return {**schemas[name], **result}
    return result


def _operation(method: dict, schemas: dict) -> Operation:
    """Read one entry of a contract section, naming an inline params schema."""
    schema = method["params"][0]["schema"]
    if "$ref" in schema:
        params = schema["$ref"].removeprefix(_PREFIX)
    else:
        params = title(method["name"]) + "Payload"
        schemas[params] = schema
    result = method.get("result")
    result = result["schema"]["$ref"].removeprefix(_PREFIX) if result else None
    return Operation(params, result, method.get("summary", ""))


def _superseded(
    contract: dict, schemas: dict, references: dict[str, set[str]]
) -> set[str]:
    """Find the schemas that only hosts without a session authority use."""
    used, declared = set(), set()
    for section in _SECTIONS.values():
        for entry in operations(contract, section):
            used.update(_references(entry))
        for entry in contract.get(section, []):
            declared.update(_references(entry))
    used, declared = _reachable(used, references), _reachable(declared, references)
    # Components that no method refers to are part of the contract as well.
    standalone = _reachable(set(schemas) - used - declared, references)
    return declared - used - standalone


def _modules(
    roots: dict[str, set[str]], schemas: Iterable[str], references: dict[str, set[str]]
) -> dict[str, str]:
    """Assign each schema to the only namespace that uses it, else to shared."""
    owners: dict[str, set[str]] = defaultdict(set)
    for namespace, names in roots.items():
        for name in _reachable(names, references):
            owners[name].add(namespace)
    # Unreferenced contract components are public too. Their dependencies
    # must stay available without introducing imports between domains.
    for name in _reachable(set(schemas) - owners.keys(), references):
        owners[name].add("shared")
    return {
        name: next(iter(names)) if len(names) == 1 else "shared"
        for name, names in owners.items()
    }


def _has_default_title(field_name: str, field: dict) -> bool:
    """Whether a simple field carries only the title Pydantic derives anyway."""
    # Nested schemas may use the title to name a generated model or a
    # reference to it, so only simple fields lose theirs.
    return (
        field.get("title") == field_name.replace("_", " ").title()
        and not (_NESTED_SCHEMA_KEYS & field.keys())
        and all(
            branch.keys() <= _SIMPLE_BRANCH_KEYS for branch in field.get("anyOf", ())
        )
    )


def _apply_direction(schema: dict, *, outgoing: bool) -> None:
    """Close object schemas the client sends and open the ones it receives."""
    if schema.get("type") == "object" and (
        "properties" in schema or schema.get("additionalProperties") is False
    ):
        schema["additionalProperties"] = not outgoing
        schema.setdefault("properties", {})
    for field_name, field in schema.get("properties", {}).items():
        if _has_default_title(field_name, field):
            del field["title"]


def read_contract(raw: bytes) -> tuple[dict, dict[str, Table]]:
    """Return the schema bundle for model generation and the contract's tables."""
    contract = json.loads(raw)
    schemas = contract["components"]["schemas"]
    references = {name: _references(schema) for name, schema in schemas.items()}
    for name in _superseded(contract, schemas, references):
        del schemas[name]
    tables: dict[str, Table] = {}
    roots: dict[str, set[str]] = defaultdict(set)
    outgoing: set[str] = set()
    for key, section in _SECTIONS.items():
        tables[key] = {}
        for method in operations(contract, section):
            name = method["name"]
            operation = _operation(method, schemas)
            tables[key][name] = operation
            namespace = identifier(name.split(".")[0]) if name != "ping" else "gateway"
            roots[namespace].add(operation.params)
            if operation.result:
                roots[namespace].add(operation.result)
            if section == METHODS:
                outgoing.add(operation.params)
            elif section == _SERVER_REQUESTS and operation.result:
                outgoing.add(operation.result)

    references = {name: _references(schema) for name, schema in schemas.items()}
    modules = _modules(roots, schemas, references)
    outgoing = _reachable(outgoing, references)
    definitions = {}
    for name, schema in schemas.items():
        _apply_direction(schema, outgoing=name in outgoing)
        definitions[f"{modules[name]}.{name}"] = _rewrite(schema, schemas, modules)
    return {"$defs": definitions}, tables
