"""Render Python modules from the contract and the SDK's Jinja templates."""

from collections import defaultdict
from collections.abc import Iterable
from pathlib import Path
from textwrap import fill

from jinja2 import Environment, PackageLoader, StrictUndefined

from .contract import Table, identifier, models_module, title
from .signatures import Method, method_signature, parameter_fields

_NAMESPACE_SUFFIX = "Methods"
_BACKSLASH = chr(92)


def _docstring(summary: str) -> str:
    if '"""' in summary or _BACKSLASH in summary:
        return repr(summary)
    return '"""' + fill(summary, width=72) + '"""'


def _models(*tables: Table) -> set[str]:
    return {
        model
        for table in tables
        for op in table.values()
        for model in (op.params, op.result)
        if model
    }


def _imports(
    models: Iterable[str], locations: dict[str, str], package: str | None = None
) -> dict[str, list[str]]:
    """Group models by the module that defines them, relative inside a package."""
    imports: dict[str, list[str]] = defaultdict(list)
    for model in sorted(models):
        owner = locations[model]
        imports[".models" if owner == package else models_module(owner)].append(model)
    return imports


def _method_models(group: list[Method], locations: dict[str, str]) -> set[str]:
    models = {model for rpc in group for model in rpc.models}
    for rpc in group:
        for field in rpc.fields:
            models.update(field.dependencies & locations.keys())
    return models


def _environment() -> Environment:
    # The templates render Python source, where HTML escaping would corrupt code.
    templates = Environment(  # noqa: S701
        loader=PackageLoader("hermes_gateway_client.codegen", "templates"),
        undefined=StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True,
    )
    templates.filters.update(
        repr=repr,
        docstring=_docstring,
        class_name=title,
        member=lambda name: name.replace(".", "_").upper(),
    )
    return templates


def _method_groups(tables: dict[str, Table], tree: Path) -> dict[str, list[Method]]:
    """Group the methods of both dialects by namespace; the root has none."""
    methods, canonical = tables["CLIENT_METHODS"], tables["CANONICAL_METHODS"]
    fields = parameter_fields(tree, _models(methods, canonical))
    groups: dict[str, list[Method]] = defaultdict(list)
    for name in sorted(methods | canonical):
        namespace, dot, leaf = name.partition(".")
        variants = (methods.get(name), canonical.get(name))
        groups[namespace if dot else ""].append(
            method_signature(name, identifier(leaf or name), variants, fields)
        )
    return groups


def _event_sources(
    templates: Environment, tables: dict[str, Table], locations: dict[str, str]
) -> dict[str, str]:
    notifications, requests = tables["NOTIFICATIONS"], tables["SERVER_REQUESTS"]
    event_names = [title(name) for name in sorted(notifications)]
    names = sorted(
        [
            *event_names,
            "SERVER_REQUESTS",
            "EventType",
            "GatewayEvent",
            "ServerHandlers",
            "ServerRequestType",
        ]
    )
    return {
        "events/notifications.py": templates.get_template(
            "notifications.py.jinja"
        ).render(
            imports=_imports(_models(notifications, requests), locations),
            variants=event_names,
            notifications=notifications,
            requests=requests,
        ),
        "events/__init__.py": templates.get_template("events_init.py.jinja").render(
            names=names,
            exports=sorted([*names, "ApprovalRequest", "ClarifyRequest", "TurnEvent"]),
        ),
    }


def render_sources(
    tables: dict[str, Table],
    version: str,
    digest: str,
    locations: dict[str, str],
    tree: Path,
) -> dict[str, str]:
    """Render every generated module except the Pydantic model declarations."""
    templates = _environment()
    groups = _method_groups(tables, tree)
    root = groups.pop("", [])
    namespaces = {identifier(name): title(name) + _NAMESPACE_SUFFIX for name in groups}

    files = {
        "domains/__init__.py": templates.get_template("domains_init.py.jinja").render(
            namespaces=namespaces
        ),
        "facade.py": templates.get_template("facade.py.jinja").render(
            methods=root,
            imports=_imports(_method_models(root, locations), locations),
            namespaces=namespaces,
        ),
        "contract.py": templates.get_template("contract.py.jinja").render(
            version=version, digest=digest
        ),
    }
    for owner in sorted(set(locations.values()) - {"shared"}):
        files[f"domains/{owner}/__init__.py"] = (
            f'"""Models for the {owner} namespace."""'
        )
    domain = templates.get_template("domain.py.jinja")
    for name, group in groups.items():
        module = identifier(name)
        cls = namespaces[module]
        files[f"domains/{module}/__init__.py"] = (
            f'"""{name} gateway namespace."""\n'
            f"from .methods import {cls}\n\n__all__ = [{cls!r}]"
        )
        files[f"domains/{module}/methods.py"] = domain.render(
            methods=group,
            imports=_imports(_method_models(group, locations), locations, module),
            class_name=cls,
            command=title(name) + "Command",
        )
    return files | _event_sources(templates, tables, locations)
