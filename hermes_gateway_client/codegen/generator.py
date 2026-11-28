"""Generate and verify the checked-in gateway bindings."""

from __future__ import annotations

import ast
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from .contract import Operation, Table, read_contract
from .discriminators import name_tags
from .render import event_types, facade, registry

HEADER = "# DO NOT EDIT. Generated from Hermes "
SENTINEL_IMPORT = "from pydantic.experimental.missing_sentinel import MISSING"
# Pydantic promoted the omission sentinel to its public API in 2.14.
SENTINEL_COMPAT = f"try:\n    from pydantic import MISSING as MISSING\nexcept ImportError:\n    {SENTINEL_IMPORT} as MISSING"


def _models(schema: dict, workspace: Path, output: Path) -> set[str]:
    bundle = workspace / "schema.json"
    # Preserve the published name of the inline connectors item schema.
    definitions = schema["$defs"]
    if owner := definitions.get("connectors.ConnectorsConnectParams"):
        connectors = owner["properties"].get("connectors", {})
        if connectors.get("items", {}).get("type") == "string":
            definitions["connectors.Connector1"] = connectors["items"]
            connectors["items"] = {"$ref": "#/$defs/connectors.Connector1"}
    bundle.write_text(json.dumps(schema), encoding="utf-8")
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
            str(output),
            "--output-model-type",
            "pydantic_v2.BaseModel",
            "--treat-dot-as-module",
            "--use-exact-imports",
            "--use-annotated",
            "--all-exports-scope",
            "recursive",
            "--enum-field-as-literal",
            "all",
            "--keep-enum-literal-aliases",
            "--keep-field-defaults-off-branch-roots",
            "--strict-nullable",
            "--use-missing-sentinel",
            "--formatters",
            "builtin",
            "--target-python-version",
            "3.11",
            "--disable-timestamp",
        ],
        check=True,
    )

    emitted: set[str] = set()
    tag_exports: dict[str, list[str]] = {}
    for module in sorted(output.glob("*.py")):
        source = module.read_text(encoding="utf-8")
        names = [
            node.name
            for node in ast.parse(source).body
            if isinstance(node, ast.ClassDef)
        ]
        if overlap := emitted.intersection(names):
            raise ValueError(
                f"Ambiguous public model names in {module.name}: {sorted(overlap)}"
            )
        emitted.update(names)
        # Keep a single provenance header, shared by all generated modules.
        source, tags = name_tags(source[source.index("from __future__") :])
        if tags:
            tag_exports[module.stem] = tags
        module.write_text(
            source.replace(SENTINEL_IMPORT, "from ._missing import MISSING"),
            encoding="utf-8",
        )
    index = output / "__init__.py"
    source = index.read_text(encoding="utf-8")
    exports = [
        f"from .{module} import {', '.join(names)}"
        for module, names in tag_exports.items()
    ]
    extra = ", ".join(repr(name) for names in tag_exports.values() for name in names)
    if extra:
        source = source.replace(
            "__all__ = [", "\n".join(exports) + f"\n__all__ = [{extra},", 1
        )
        index.write_text(source, encoding="utf-8")
    (output / "_missing.py").write_text(SENTINEL_COMPAT, encoding="utf-8")
    return emitted


def _resolve(tables: dict[str, Table], emitted: set[str]) -> dict[str, Table]:
    def model(name: str) -> str:
        if name in emitted:
            return name
        candidate = "Field" + name.lstrip("_")
        if candidate not in emitted:
            raise ValueError(f"No model generated for {name}")
        return candidate

    return {
        key: {
            name: Operation(
                model(op.params),
                model(op.result) if op.result else None,
                op.summary,
                op.optional_params,
            )
            for name, op in table.items()
        }
        for key, table in tables.items()
    }


def _render(raw: bytes, version: str, workspace: Path) -> Path:
    schema, tables = read_contract(raw)
    digest = hashlib.sha256(raw).hexdigest()
    header = f"{HEADER}{version}\n# Contract SHA-256: {digest}\n"
    tree = workspace / "_generated"
    tree.mkdir()
    tables = _resolve(tables, _models(schema, workspace, tree / "models"))
    files = facade(tables["CLIENT_METHODS"], tables["CANONICAL_METHODS"])
    files.update(
        {
            "__init__.py": '"""Generated Hermes gateway bindings."""',
            "registry.py": registry(tables, version, digest),
            "events.py": event_types(
                tables["NOTIFICATIONS"], tables["SERVER_REQUESTS"]
            ),
        }
    )
    for filename, content in files.items():
        path = tree / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    for path in tree.rglob("*.py"):
        path.write_text(
            header + path.read_text(encoding="utf-8").strip() + "\n",
            encoding="utf-8",
            newline="\n",
        )
    # Use fixed settings even when invoked from another project's checkout.
    ruff = [sys.executable, "-m", "ruff"]
    options = [
        "--isolated",
        "--target-version",
        "py311",
        "--config",
        "format.skip-magic-trailing-comma=true",
        "--config",
        "lint.isort.split-on-trailing-comma=false",
    ]
    subprocess.run(
        [*ruff, "check", *options, "--select", "I,F401", "--fix", str(tree)], check=True
    )
    subprocess.run([*ruff, "format", *options, str(tree)], check=True)
    return tree


def generate(raw: bytes, version: str, out: Path, *, check: bool = False) -> None:
    """Update generated sources, or report differences without modifying the output."""
    with tempfile.TemporaryDirectory() as tmp:
        tree = _render(raw, version, Path(tmp))
        expected = {p.relative_to(tree): p.read_bytes() for p in tree.rglob("*.py")}
        actual = {p.relative_to(out): p for p in out.rglob("*.py")}
        changed = [
            p
            for p, content in expected.items()
            if p not in actual
            or actual[p].read_text(encoding="utf-8") != content.decode()
        ]
        obsolete = [
            p
            for p in actual.keys() - expected.keys()
            if actual[p].read_bytes().startswith(HEADER.encode())
        ]
        if check and (changed or obsolete):
            paths = ", ".join(str(p) for p in sorted(changed + obsolete))
            raise SystemExit(f"Generated code differs: {paths}")
        for p in changed:
            target = out / p
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(expected[p])
        for p in obsolete:
            actual[p].unlink()
