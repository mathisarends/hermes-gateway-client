"""Render the typed RPC namespaces, event envelopes and lookup tables."""

from __future__ import annotations

import textwrap
from collections import defaultdict

from .contract import Operation, Table, identifier, title


def _method(name: str, variants: list[Operation]) -> str:
    function = identifier(name.partition(".")[2] or name)
    params = list(dict.fromkeys(op.params for op in variants))
    results = list(dict.fromkeys(str(op.result) for op in variants))

    def signature(param: str, result: str) -> str:
        return f"    async def {function}(self, params: {param}, *, timeout: float = 30) -> {result}:"

    lines = []
    if len(params) > 1 and len(results) > 1:
        for param, result in zip(params, results, strict=True):
            lines.extend(["    @overload", signature(param, result) + " ..."])
    param, result = " | ".join(params), " | ".join(results)
    if len(params) == 1 and all(op.optional_params for op in variants):
        param += " | None = None"
    lines.append(signature(param, result))
    if variants[0].summary:
        summary = variants[0].summary
        if '"""' in summary or chr(92) in summary:
            lines.append("        " + repr(summary))
        else:
            wrapped = textwrap.fill(summary, width=72)
            lines.append(textwrap.indent(f'"""{wrapped}"""', "        "))
    expected = results[0] if len(results) == 1 else "(" + ", ".join(results) + ")"
    lines.append(
        f"        return await self._call({name!r}, params, {expected}, timeout=timeout)"
    )
    return "\n".join(lines)


def facade(methods: Table, canonical: Table) -> dict[str, str]:
    groups: dict[str, list[str]] = defaultdict(list)
    model_names: dict[str, set[str]] = defaultdict(set)
    for name in sorted(methods | canonical):
        namespace, dot, _ = name.partition(".")
        variants = [table[name] for table in (methods, canonical) if name in table]
        group = namespace if dot else ""
        groups[group].append(_method(name, variants))
        for op in variants:
            model_names[group].update((op.params, str(op.result)))
    files = {"domains/__init__.py": '"""Typed gateway method namespaces."""'}

    def imports_for(group: str) -> str:
        names = ", ".join(sorted(model_names[group]))
        return f"from hermes_gateway_client.models import {names}" if names else ""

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
                "from typing import overload",
                imports_for(group),
                "from hermes_gateway_client.rpc import RpcNamespace",
                f"class {cls}(RpcNamespace):",
                *functions,
            ]
        )
    files["api.py"] = "\n".join(
        [
            "from typing import overload",
            imports_for(""),
            "from hermes_gateway_client.rpc import Invoke, RpcNamespace",
            *imports,
            "class GatewayFacade(RpcNamespace):",
            "    def __init__(self, invoke: Invoke) -> None:",
            "        super().__init__(invoke)",
            *attributes,
            *root_methods,
        ]
    )
    return files


def registry(tables: dict[str, Table], version: str, digest: str) -> str:
    names = sorted(
        {
            model
            for table in tables.values()
            for op in table.values()
            for model in (op.params, op.result)
            if model
        }
    )
    source = [
        "from pydantic import BaseModel",
        "from hermes_gateway_client.models import " + ", ".join(names),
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
                f"{op.params}" if op.result is None else f"({op.params}, {op.result})"
            )
            source.append(f"    {name!r}: {value},")
        source.append("}")
    return "\n".join(source)


def event_types(notifications: Table, requests: Table) -> str:
    names = sorted(
        {
            model
            for op in (*notifications.values(), *requests.values())
            for model in (op.params, op.result)
            if model
        }
    )
    lines = [
        "from enum import StrEnum",
        "from typing import Annotated, Literal, TypedDict",
        "from collections.abc import Awaitable, Callable",
        "from pydantic import BaseModel, ConfigDict, Field",
        "from hermes_gateway_client.models import " + ", ".join(names),
    ]
    for enum, table in (("EventType", notifications), ("ServerRequestType", requests)):
        lines.append(f"class {enum}(StrEnum):")
        lines.extend(
            f"    {name.replace('.', '_').upper()} = {name!r}" for name in sorted(table)
        )
    lines.extend(
        [
            "class EventEnvelope(BaseModel):",
            "    model_config = ConfigDict(extra='allow')",
            "    session_id: str | None = None",
            "    admission_id: str | None = None",
        ]
    )
    variants = []
    for name, op in sorted(notifications.items()):
        cls = title(name)
        tag = "EventType." + name.replace(".", "_").upper()
        lines.extend(
            [
                f"class {cls}(EventEnvelope):",
                f"    type: Literal[{tag}] = {tag}",
                f"    payload: {op.params}",
            ]
        )
        variants.append(cls)
    lines.append(
        "GatewayEvent = Annotated["
        + " | ".join(variants)
        + ", Field(discriminator='type')]"
    )
    lines.append("ServerHandlers = TypedDict('ServerHandlers', {")
    for name, op in sorted(requests.items()):
        lines.append(f"    {name!r}: Callable[[{op.params}], Awaitable[{op.result}]],")
    lines.append("}, total=False)")
    exports = [
        "EventType",
        "ServerRequestType",
        "ServerHandlers",
        "GatewayEvent",
        *variants,
    ]
    lines.append(f"__all__ = {sorted(exports)!r}")
    return "\n".join(lines)
