"""Read the OpenRPC method tables and prepare JSON Schema for model generation."""

from __future__ import annotations

import json
import keyword
import re
from collections import defaultdict
from dataclasses import dataclass
from typing import Any

PREFIX = "#/components/schemas/"
SECTIONS = {
    "CLIENT_METHODS": "methods",
    "CANONICAL_METHODS": "x-canonical-methods",
    "SERVER_REQUESTS": "x-server-requests",
    "NOTIFICATIONS": "x-notifications",
}


@dataclass(frozen=True)
class Operation:
    params: str
    result: str | None
    summary: str


Table = dict[str, Operation]


def models_module(owner: str) -> str:
    if owner == "shared":
        return "hermes_gateway_client.domains.models"
    return f"hermes_gateway_client.domains.{owner}.models"


def identifier(name: str) -> str:
    name = name.replace(".", "_")
    return name + "_" if keyword.iskeyword(name) else name


def title(name: str) -> str:
    return "".join(part.capitalize() for part in re.split("[._]", name))


def _references(node: Any) -> set[str]:
    if isinstance(node, list):
        return set().union(*(_references(item) for item in node))
    if isinstance(node, dict):
        names = set().union(*(_references(value) for value in node.values()))
        if "$ref" in node:
            names.add(node["$ref"].removeprefix(PREFIX))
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
    if isinstance(node, str) and node.startswith(PREFIX):
        # Discriminator mappings also carry schema references.
        name = node.removeprefix(PREFIX)
        return f"#/$defs/{modules[name]}.{name}"
    if isinstance(node, list):
        return [_rewrite(item, schemas, modules) for item in node]
    if not isinstance(node, dict):
        return node
    result = {key: _rewrite(value, schemas, modules) for key, value in node.items()}
    if "$ref" in node:
        name = node["$ref"].removeprefix(PREFIX)
        if "enum" in schemas[name]:
            del result["$ref"]
            return {**schemas[name], **result}
    return result


def read_contract(raw: bytes) -> tuple[dict, dict[str, Table]]:
    contract = json.loads(raw)
    schemas = contract["components"]["schemas"]
    tables: dict[str, Table] = {}
    roots: dict[str, set[str]] = defaultdict(set)
    outgoing: set[str] = set()
    for key, section in SECTIONS.items():
        table: Table = {}
        for method in contract.get(section, []):
            name = method["name"]
            schema = method["params"][0]["schema"]
            if "$ref" in schema:
                params = schema["$ref"].removeprefix(PREFIX)
            else:
                params = title(name) + "Payload"
                schemas[params] = schema
            result = method.get("result")
            result = result["schema"]["$ref"].removeprefix(PREFIX) if result else None
            table[name] = Operation(params, result, method.get("summary", ""))
            namespace = identifier(name.split(".")[0]) if name != "ping" else "gateway"
            roots[namespace].add(params)
            if result:
                roots[namespace].add(result)
            if section in ("methods", "x-canonical-methods"):
                outgoing.add(params)
            elif section == "x-server-requests" and result:
                outgoing.add(result)
        tables[key] = table

    references = {name: _references(schema) for name, schema in schemas.items()}
    owners: dict[str, set[str]] = defaultdict(set)
    for namespace, names in roots.items():
        for name in _reachable(names, references):
            owners[name].add(namespace)
    # Unreferenced contract components are public too. Their dependencies
    # must stay available without introducing imports between domains.
    for name in _reachable(schemas.keys() - owners.keys(), references):
        owners[name].add("shared")
    modules = {
        name: next(iter(names)) if len(names) == 1 else "shared"
        for name, names in owners.items()
    }
    outgoing = _reachable(outgoing, references)
    definitions = {}
    for name, schema in schemas.items():
        if schema.get("type") == "object" and (
            "properties" in schema or schema.get("additionalProperties") is False
        ):
            schema["additionalProperties"] = name not in outgoing
            schema.setdefault("properties", {})
        for field_name, field in schema.get("properties", {}).items():
            # Pydantic titles simple fields automatically. Nested schemas may
            # use the title to name a generated model or a reference to it.
            if (
                field.get("title") == field_name.replace("_", " ").title()
                and not (
                    {"$ref", "oneOf", "allOf", "items", "properties"} & field.keys()
                )
                and all(
                    branch.keys() <= {"type", "enum", "const"}
                    for branch in field.get("anyOf", ())
                )
            ):
                del field["title"]
        definitions[f"{modules[name]}.{name}"] = _rewrite(schema, schemas, modules)
    return {"$defs": definitions}, tables
