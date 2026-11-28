"""Generate and verify the checked-in gateway bindings."""

from __future__ import annotations

import ast
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from .contract import Operation, Table, models_module, read_contract
from .discriminators import name_tags

HEADER = "# DO NOT EDIT. Generated from Hermes "
SENTINEL_IMPORT = "from pydantic.experimental.missing_sentinel import MISSING"


def _use_model_bases(source: str, requests: set[str]) -> str:
    """Inherit a field policy only when it exactly matches the schema compiler's."""
    module = ast.parse(source)
    bases = set()
    for cls in module.body:
        if not isinstance(cls, ast.ClassDef) or [ast.unparse(b) for b in cls.bases] != [
            "BaseModel"
        ]:
            continue
        base = "RequestParams" if cls.name in requests else "IncomingModel"
        extra = "forbid" if base == "RequestParams" else "allow"
        for node in cls.body:
            if (
                isinstance(node, ast.Assign)
                and ast.unparse(node) == f"model_config = ConfigDict(extra='{extra}')"
            ):
                cls.bases = [ast.Name(id=base, ctx=ast.Load())]
                cls.body.remove(node)
                if not cls.body:
                    cls.body.append(ast.Pass())
                bases.add(base)
                break
    if not bases:
        return source
    imports = ", ".join(sorted(bases))
    return ast.unparse(module).replace(
        "from __future__ import annotations",
        f"from __future__ import annotations\nfrom hermes_gateway_client._model import {imports}",
        1,
    )


def _models(
    schema: dict, workspace: Path, tree: Path, requests: set[str]
) -> dict[str, str]:
    output = workspace / "schema_modules"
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

    locations: dict[str, str] = {}
    tag_exports: dict[str, list[str]] = {}
    for module in sorted(output.glob("*.py")):
        source = module.read_text(encoding="utf-8")
        names = [
            node.name
            for node in ast.parse(source).body
            if isinstance(node, ast.ClassDef)
        ]
        if overlap := locations.keys() & set(names):
            raise ValueError(
                f"Ambiguous public model names in {module.name}: {sorted(overlap)}"
            )
        locations.update(dict.fromkeys(names, module.stem))
        # Keep a single provenance header, shared by all generated modules.
        source, tags = name_tags(source[source.index("from __future__") :])
        source = _use_model_bases(source, requests)
        locations.update(dict.fromkeys(tags, module.stem))
        if tags:
            tag_exports[module.stem] = tags
        if module.stem == "__init__":
            # The schema compiler emits the flat public export list here.
            target = tree / "models.py"
        else:
            target = tree.joinpath(
                *models_module(module.stem).split(".")[1:]
            ).with_suffix(".py")
            target.parent.mkdir(parents=True, exist_ok=True)
        source = re.sub(
            r"^from \.(\w+) import ",
            lambda match: f"from {models_module(match[1])} import ",
            source,
            flags=re.MULTILINE,
        )
        target.write_text(
            source.replace(
                SENTINEL_IMPORT, "from hermes_gateway_client._compat import MISSING"
            ),
            encoding="utf-8",
        )
    index = tree / "models.py"
    source = index.read_text(encoding="utf-8")
    exports = [
        f"from {models_module(module)} import {', '.join(names)}"
        for module, names in tag_exports.items()
    ]
    extra = ", ".join(repr(name) for names in tag_exports.values() for name in names)
    if extra:
        source = source.replace(
            "__all__ = [", "\n".join(exports) + f"\n__all__ = [{extra},", 1
        )
        index.write_text(source, encoding="utf-8")
    return locations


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
                model(op.params), model(op.result) if op.result else None, op.summary
            )
            for name, op in table.items()
        }
        for key, table in tables.items()
    }


def _render(raw: bytes, version: str, workspace: Path) -> Path:
    schema, tables = read_contract(raw)
    digest = hashlib.sha256(raw).hexdigest()
    header = f"{HEADER}{version}\n# Contract SHA-256: {digest}\n"
    tree = workspace / "bindings"
    tree.mkdir()
    requests = {
        op.params
        for key in ("CLIENT_METHODS", "CANONICAL_METHODS")
        for op in tables[key].values()
    }
    requests.update(
        "Field" + name.lstrip("_") for name in tuple(requests) if name.startswith("_")
    )
    locations = _models(schema, workspace, tree, requests)
    tables = _resolve(tables, set(locations))
    from .render import render_sources

    files = render_sources(tables, version, digest, locations, tree)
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
    options.extend(
        ["--config", 'lint.isort.known-first-party=["hermes_gateway_client"]']
    )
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
            if p in actual and not actual[p].read_bytes().startswith(HEADER.encode()):
                raise ValueError(
                    f"Generated module conflicts with a handwritten file: {actual[p]}"
                )
        for p in changed:
            target = out / p
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(expected[p])
        for p in obsolete:
            actual[p].unlink()
