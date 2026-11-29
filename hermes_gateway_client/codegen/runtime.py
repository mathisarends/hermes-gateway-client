"""Copy the handwritten client runtime into a generated package."""

import ast
import re
from collections import defaultdict
from collections.abc import Iterable
from pathlib import Path

from .contract import CANONICAL_METHODS, identifier, models_module
from .failures import UnsupportedContractError

PACKAGE = "hermes_gateway_client"
PACKAGE_ROOT = Path(__file__).resolve().parent.parent
_OLDEST_RELEASE = "v0.23.1"
# The methods that sessions and turns call with the schema of a session authority.
_AUTHORITY_METHODS = frozenset(
    {"approval.respond", "clarify.respond", "prompt.submit", "session.create"}
)
_ABSOLUTE_IMPORT = re.compile(
    rf"^(\s*from ){PACKAGE}((?:\.\w+)*) import ", re.MULTILINE
)


def runtime_modules(generated: set[Path]) -> list[Path]:
    """List the handwritten modules a client needs next to its generated ones."""
    return sorted(
        path
        for source in PACKAGE_ROOT.rglob("*.py")
        if (path := source.relative_to(PACKAGE_ROOT)) not in generated
        and path.parts[0] not in {"codegen", "domains"}
    )


def relocate_models(path: Path, source: str, locations: dict[str, str]) -> str:
    """Import models from where this contract puts them, as sharing moves them."""
    lines = source.splitlines()
    missing = []
    for node in reversed(ast.parse(source).body):
        if not isinstance(node, ast.ImportFrom) or not _imports_models(path, node):
            continue
        names = [alias.name for alias in node.names]
        missing.extend(name for name in names if name not in locations)
        owners: dict[str, list[str]] = defaultdict(list)
        for name in names:
            owners[locations.get(name, "shared")].append(name)
        if list(owners) == [_owner(path, node)]:
            continue
        lines[node.lineno - 1 : node.end_lineno] = [
            f"from {models_module(owner)} import {', '.join(sorted(members))}"
            for owner, members in sorted(owners.items())
        ]
    if missing:
        message = (
            "This Hermes revision does not define "
            f"{', '.join(sorted(missing))}, which the client runtime needs. "
            f"The oldest supported release is {_OLDEST_RELEASE}"
        )
        raise UnsupportedContractError(message)
    return "\n".join(lines) + "\n"


def require_session_authority(contract: dict) -> None:
    """Refuse a contract whose gateway cannot run sessions for the client."""
    served = {method["name"] for method in contract.get(CANONICAL_METHODS, [])}
    if missing := _AUTHORITY_METHODS - served:
        message = (
            "In this Hermes revision, no session authority serves "
            f"{', '.join(sorted(missing))}, which the client runtime needs. "
            f"The oldest supported release is {_OLDEST_RELEASE}"
        )
        raise UnsupportedContractError(message)


def require_free_names(methods: Iterable[str]) -> None:
    """Refuse a contract whose names would shadow each other on the client."""
    roots, namespaces = set(), set()
    for method in methods:
        name, dot, _ = method.partition(".")
        (namespaces if dot else roots).add(identifier(name))
    taken = ((roots | namespaces) & _client_members()) | (roots & namespaces)
    if taken:
        message = (
            "The contract reuses names that already mean something else on the "
            f"client: {', '.join(sorted(taken))}"
        )
        raise UnsupportedContractError(message)


def relative_imports(path: Path, source: str) -> str:
    """Make a module importable under any package name."""
    prefix = "." * len(path.parts)

    def replace(match: re.Match[str]) -> str:
        return f"{match[1]}{prefix}{match[2].removeprefix('.')} import "

    return _ABSOLUTE_IMPORT.sub(replace, source)


def _client_members() -> set[str]:
    """Name every member that HermesGatewayClient defines by hand."""
    source = (PACKAGE_ROOT / "client.py").read_text(encoding="utf-8")
    (client,) = (
        node
        for node in ast.parse(source).body
        if isinstance(node, ast.ClassDef) and node.name == "HermesGatewayClient"
    )
    members = set()
    for node in client.body:
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
            members.add(node.name)
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            members.add(node.target.id)
    for node in ast.walk(client):
        if (
            isinstance(node, ast.Attribute)
            and isinstance(node.ctx, ast.Store)
            and isinstance(node.value, ast.Name)
            and node.value.id == "self"
        ):
            members.add(node.attr)
    return members


def _absolute_module(path: Path, node: ast.ImportFrom) -> str:
    if not node.level:
        return node.module or ""
    package = [PACKAGE, *path.parent.parts]
    anchor = package[: len(package) - node.level + 1]
    return ".".join([*anchor, node.module or ""])


def _owner(path: Path, node: ast.ImportFrom) -> str:
    module = _absolute_module(path, node)
    return "shared" if module == models_module("shared") else module.split(".")[2]


def _imports_models(path: Path, node: ast.ImportFrom) -> bool:
    module = _absolute_module(path, node)
    return module.startswith(f"{PACKAGE}.domains.") and module.endswith("models")
