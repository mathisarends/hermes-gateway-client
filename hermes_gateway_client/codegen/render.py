"""Render the typed RPC namespaces, subscription overloads and lookup tables."""

from __future__ import annotations

from collections import defaultdict

from .contract import Operation, Table, identifier, title


def _method(name: str, variants: list[Operation]) -> str:
    function = identifier(name.partition(".")[2] or name)
    params = list(dict.fromkeys(f"models.{op.params}" for op in variants))
    results = list(dict.fromkeys(f"models.{op.result}" for op in variants))

    def signature(param: str, result: str) -> str:
        return f"    async def {function}(self, params: {param}, *, timeout: float = 30) -> {result}:"

    lines = []
    if len(params) > 1 and len(results) > 1:
        for param, result in zip(params, results, strict=True):
            lines.extend(["    @overload", signature(param, result) + " ..."])
    param, result = " | ".join(params), " | ".join(results)
    lines += [
        signature(param, result),
        f"        return cast({result}, await self._invoke({name!r}, params, timeout))",
    ]
    return "\n".join(lines)


def facade(methods: Table, canonical: Table) -> dict[str, str]:
    groups: dict[str, list[str]] = defaultdict(list)
    for name in sorted(methods | canonical):
        namespace, dot, _ = name.partition(".")
        variants = [table[name] for table in (methods, canonical) if name in table]
        groups[namespace if dot else ""].append(_method(name, variants))
    files = {"domains/__init__.py": '"""Typed gateway method namespaces."""'}
    files["domains/_base.py"] = """from collections.abc import Awaitable, Callable
from pydantic import BaseModel

Invoke = Callable[[str, BaseModel, float], Awaitable[BaseModel]]

class Namespace:
    def __init__(self, invoke: Invoke) -> None:
        self._invoke = invoke
"""
    root_methods = groups.pop("", [])
    imports = []
    attributes = []
    for group, functions in groups.items():
        module = identifier(group)
        cls = title(group) + "API"
        imports.append(f"from .domains.{module} import {cls}")
        attributes.append(f"        self.{module} = {cls}(invoke)")
        files[f"domains/{module}.py"] = "\n\n".join(
            [
                "from __future__ import annotations\nfrom typing import cast, overload\n"
                "from .. import models\nfrom ._base import Namespace",
                f"class {cls}(Namespace):",
                *functions,
            ]
        )
    files["api.py"] = "\n".join(
        [
            "from __future__ import annotations",
            "from typing import cast, overload",
            "from . import models",
            "from .domains._base import Invoke, Namespace",
            *imports,
            "class GatewayFacade(Namespace):",
            "    def __init__(self, invoke: Invoke) -> None:",
            "        super().__init__(invoke)",
            *attributes,
            *root_methods,
        ]
    )
    return files


def registry(tables: dict[str, Table], version: str, digest: str) -> str:
    source = [
        "from pydantic import BaseModel",
        "from . import models",
        f"HERMES_VERSION = {version!r}",
        f"CONTRACT_SHA256 = {digest!r}",
    ]
    for key, table in tables.items():
        value_type = (
            "type[BaseModel]"
            if key == "NOTIFICATIONS"
            else "tuple[type[BaseModel], type[BaseModel]]"
        )
        source.append(f"\n{key}: dict[str, {value_type}] = {{")
        for name, op in sorted(table.items()):
            value = (
                f"models.{op.params}"
                if op.result is None
                else f"(models.{op.params}, models.{op.result})"
            )
            source.append(f"    {name!r}: {value},")
        source.append("}")
    return "\n".join(source)


def subscriptions(notifications: Table, requests: Table) -> str:
    lines = [
        "from __future__ import annotations",
        "from collections.abc import Awaitable, Callable",
        "from typing import Any, Literal, overload",
        "from . import models",
        "Unsubscribe = Callable[[], None]",
        "class Subscriptions:",
        "    def _register(self, kind: str, name: str, handler: Callable[..., Any]) -> Unsubscribe:",
        "        raise NotImplementedError",
    ]
    for kind, entries in (("on", notifications), ("handle", requests)):
        for name, op in sorted(entries.items()):
            result = "None" if op.result is None else "models." + op.result
            lines.extend(
                [
                    "    @overload",
                    f"    def {kind}(self, name: Literal[{name!r}]) -> Callable[[Callable[[models.{op.params}], Awaitable[{result}]]], Unsubscribe]: ...",
                ]
            )
        lines.extend(
            [
                f"    def {kind}(self, name: str) -> Callable[[Callable[..., Any]], Unsubscribe]:",
                f"        return lambda handler: self._register({kind!r}, name, handler)",
            ]
        )
    return "\n".join(lines)
