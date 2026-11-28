"""Generate the typed API from an immutable Hermes OpenRPC revision."""

from __future__ import annotations

import argparse
import hashlib
import json
import keyword
import re
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path
from urllib.request import urlopen

VERSION = "5db6268e3ecb67fc1ff5a0d9be905228612ec519"
CONTRACT = "apps/shared/src/gateway-contract.openrpc.json"
PREFIX = "#/components/schemas/"


def identifier(name: str) -> str:
    name = name.replace(".", "_")
    return name + "_" if keyword.iskeyword(name) else name


def title(name: str) -> str:
    return "".join(part.capitalize() for part in re.split("[._]", name))


def prepare_schema(node: object, schemas: dict, references: set[str]) -> object:
    """Keep enum-valued fields usable as ordinary literals and record nested types."""
    if isinstance(node, list):
        return [prepare_schema(item, schemas, references) for item in node]
    if not isinstance(node, dict):
        return node
    ref = node.get("$ref")
    if isinstance(ref, str) and ref.startswith(PREFIX):
        name = ref.removeprefix(PREFIX)
        references.add(name)
        if "enum" in schemas[name]:
            return {**schemas[name], **{k: v for k, v in node.items() if k != "$ref"}}
    return {key: prepare_schema(value, schemas, references) for key, value in node.items()}


def facade(methods: dict, canonical: dict) -> str:
    groups: dict[str, list[str]] = defaultdict(list)
    for name in sorted(methods | canonical):
        namespace, dot, leaf = name.partition(".")
        variants = [table[name] for table in (methods, canonical) if name in table]
        params, results = (list(dict.fromkeys(column)) for column in zip(*variants))
        p = " | ".join("m." + model for model in params)
        r = " | ".join("m." + model for model in results)
        body = []
        if len(params) > 1 and len(results) > 1:
            for param, result in variants:
                body.extend(
                    [
                        "    @overload",
                        f"    async def {identifier(leaf or name)}(self, params: m.{param}, *, timeout: float = 30) -> m.{result}: ...",
                    ]
                )
        body.extend(
            [
                f"    async def {identifier(leaf or name)}(self, params: {p}, *, timeout: float = 30) -> {r}:",
                f"        return cast({r}, await self._invoke({name!r}, params, timeout))",
            ]
        )
        groups[namespace if dot else ""].append("\n".join(body))

    source = [
        "from __future__ import annotations",
        "from collections.abc import Awaitable, Callable",
        "from typing import cast, overload",
        "from pydantic import BaseModel",
        "from . import models as m",
        "\nInvoke = Callable[[str, BaseModel, float], Awaitable[BaseModel]]",
        "\nclass _Namespace:\n    def __init__(self, invoke: Invoke) -> None:\n        self._invoke = invoke",
    ]
    root = groups.pop("", [])
    for group, functions in groups.items():
        source.append(f"\nclass {title(group)}API(_Namespace):")
        source.extend("\n" + f for f in functions)
    source.append(
        "\nclass GatewayFacade(_Namespace):\n    def __init__(self, invoke: Invoke) -> None:\n        super().__init__(invoke)"
    )
    source.extend(f"        self.{identifier(g)} = {title(g)}API(invoke)" for g in groups)
    source.extend("\n" + f for f in root)
    return "\n".join(source)


def subscriptions(notifications: dict, requests: dict) -> str:
    lines = [
        "from __future__ import annotations",
        "from collections.abc import Awaitable, Callable",
        "from typing import Any, Literal, overload",
        "from . import models as m",
        "\nUnsubscribe = Callable[[], None]",
        "\nclass Subscriptions:",
        "    def _register(self, kind: str, name: str, handler: Callable[..., Any]) -> Unsubscribe:",
        "        raise NotImplementedError",
    ]
    for kind, entries in (("on", notifications), ("handle", requests)):
        for name, (p, r) in sorted(entries.items()):
            result = "None" if r is None else "m." + r
            lines.extend(
                [
                    "",
                    "    @overload",
                    f"    def {kind}(self, name: Literal[{name!r}]) -> Callable[[Callable[[m.{p}], Awaitable[{result}]]], Unsubscribe]: ...",
                ]
            )
        lines.extend(
            [
                "",
                f"    def {kind}(self, name: str) -> Callable[[Callable[..., Any]], Unsubscribe]:",
                f"        return lambda handler: self._register({kind!r}, name, handler)",
            ]
        )
    return "\n".join(lines)


def generate(raw: bytes, version: str, out: Path) -> None:
    contract = json.loads(raw)
    schemas = contract["components"]["schemas"]
    digest = hashlib.sha256(raw).hexdigest()
    header = f"# DO NOT EDIT. Generated from Hermes {version}\n# Contract SHA-256: {digest}\n"
    tables = {}
    outgoing = set()
    for key, section in (
        ("CLIENT_METHODS", "methods"),
        ("CANONICAL_METHODS", "x-canonical-methods"),
        ("SERVER_REQUESTS", "x-server-requests"),
        ("NOTIFICATIONS", "x-notifications"),
    ):
        table = {}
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
            table[name] = (params, result)
            if key in ("CLIENT_METHODS", "CANONICAL_METHODS"):
                outgoing.add(params)
            elif key == "SERVER_REQUESTS":
                outgoing.add(result)
        tables[key] = table

    references: dict[str, set[str]] = defaultdict(set)
    schemas = {name: prepare_schema(schema, schemas, references[name]) for name, schema in schemas.items()}
    pending = list(outgoing)
    while pending:
        children = references[pending.pop()] - outgoing
        pending.extend(children)
        outgoing.update(children)
    # Keep explicitly typed dictionaries as mappings. Validation at the wire
    # boundary supplies the direction for types used by both peers.
    for name, schema in schemas.items():
        if schema.get("type") == "object" and (
            "properties" in schema or schema.get("additionalProperties") is False
        ):
            schema["additionalProperties"] = name not in outgoing
            schema.setdefault("properties", {})

    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        bundle = Path(tmp) / "schema.json"
        bundle.write_text(json.dumps({"$defs": schemas}).replace(PREFIX, "#/$defs/"), encoding="utf-8")
        model_path = Path(tmp) / "models.py"
        subprocess.run(
            [
                sys.executable,
                "-m",
                "datamodel_code_generator",
                "--input",
                str(bundle),
                "--input-file-type",
                "jsonschema",
                "--output",
                str(model_path),
                "--output-model-type",
                "pydantic_v2.BaseModel",
                "--use-annotated",
                "--enum-field-as-literal",
                "all",
                "--keep-enum-literal-aliases",
                "--keep-field-defaults-off-branch-roots",
                "--strict-nullable",
                "--use-missing-sentinel",
                "--formatters",
                "black",
                "isort",
                "--target-python-version",
                "3.11",
                "--disable-timestamp",
            ],
            check=True,
        )
        models = model_path.read_text(encoding="utf-8")
        # Pydantic promoted the omission sentinel to its public API in 2.14.
        models = models.replace(
            "from pydantic.experimental.missing_sentinel import MISSING",
            "try:\n    from pydantic import MISSING\nexcept ImportError:\n"
            "    from pydantic.experimental.missing_sentinel import MISSING",
        )
    emitted = set(re.findall(r"^class (\w+)\(", models, re.M))

    def resolve(name: str | None) -> str | None:
        if name is None or name in emitted:
            return name
        candidate = "Field" + name.lstrip("_")
        if candidate not in emitted:
            raise ValueError(f"No model generated for {name}")
        return candidate

    registry = [
        "from pydantic import BaseModel",
        "from . import models",
        f"HERMES_VERSION = {version!r}",
        f"CONTRACT_SHA256 = {digest!r}",
    ]
    for key, table in tables.items():
        events = key == "NOTIFICATIONS"
        value_type = "type[BaseModel]" if events else "tuple[type[BaseModel], type[BaseModel]]"
        registry.append(f"\n{key}: dict[str, {value_type}] = {{")
        for name, (p, r) in sorted(table.items()):
            p, r = resolve(p), resolve(r)
            table[name] = (p, r)
            value = f"models.{p}" if events else f"(models.{p}, models.{r})"
            registry.append(f"    {name!r}: {value},")
        registry.append("}")
    files = {
        "models.py": models,
        "registry.py": "\n".join(registry),
        "api.py": facade(tables["CLIENT_METHODS"], tables["CANONICAL_METHODS"]),
        "events.py": subscriptions(tables["NOTIFICATIONS"], tables["SERVER_REQUESTS"]),
        "__init__.py": "",
    }
    for filename, content in files.items():
        (out / filename).write_text(header + content.rstrip() + "\n", encoding="utf-8", newline="\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default=VERSION, help="Hermes tag or commit")
    parser.add_argument("--contract", type=Path, help="Read a local copy of the contract")
    parser.add_argument("--output", type=Path, default=Path("hermes_gateway_client/_generated"))
    args = parser.parse_args()
    if args.contract:
        raw = args.contract.read_bytes()
    else:
        url = f"https://raw.githubusercontent.com/NousResearch/hermes-agent/{args.version}/{CONTRACT}"
        with urlopen(url, timeout=30) as response:
            raw = response.read()
    generate(raw, args.version, args.output)
