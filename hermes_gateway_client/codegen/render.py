"""Render Python modules from the contract and the SDK's Jinja templates."""

from collections import defaultdict
from dataclasses import dataclass
from textwrap import fill

from jinja2 import Environment, PackageLoader, StrictUndefined

from .contract import Operation, Table, identifier, title


@dataclass(frozen=True)
class Method:
    name: str
    function: str
    variants: list[Operation]
    params: list[str]
    results: list[str]
    optional: bool
    summary: str

    @property
    def overloaded(self) -> bool:
        return len(self.params) > 1 and len(self.results) > 1


def _docstring(summary: str) -> str:
    if '"""' in summary or chr(92) in summary:
        return repr(summary)
    return '"""' + fill(summary, width=72) + '"""'


def _models(*tables: Table) -> list[str]:
    return sorted(
        {
            model
            for table in tables
            for op in table.values()
            for model in (op.params, op.result)
            if model
        }
    )


def render_sources(
    tables: dict[str, Table], version: str, digest: str, locations: dict[str, str]
) -> dict[str, str]:
    templates = Environment(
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
    methods, canonical = tables["CLIENT_METHODS"], tables["CANONICAL_METHODS"]
    groups: dict[str, list[Method]] = defaultdict(list)
    for name in sorted(methods | canonical):
        namespace, dot, leaf = name.partition(".")
        variants = [table[name] for table in (methods, canonical) if name in table]
        params = list(dict.fromkeys(op.params for op in variants))
        results = list(dict.fromkeys(op.result for op in variants if op.result))
        groups[namespace if dot else ""].append(
            Method(
                name=name,
                function=identifier(leaf or name),
                variants=variants,
                params=params,
                results=results,
                optional=len(params) == 1
                and all(op.optional_params for op in variants),
                summary=variants[0].summary,
            )
        )

    root = groups.pop("", [])
    namespaces = {identifier(name): title(name) + "Api" for name in groups}

    def model_imports(group: list[Method]) -> list[str]:
        return sorted(
            {name for method in group for name in method.params + method.results}
        )

    files = {"domains/__init__.py": '"""Typed gateway method namespaces."""'}
    for owner in sorted(set(locations.values()) - {"__init__"}):
        files[f"domains/{owner}/__init__.py"] = (
            f'"""Models for the {owner} namespace."""'
        )
    domain = templates.get_template("domain.py.jinja")
    for name, group in groups.items():
        module = identifier(name)
        imports: dict[str, list[str]] = defaultdict(list)
        for model in model_imports(group):
            owner = locations[model]
            package = (
                ".models"
                if owner == module
                else f"hermes_gateway_client.domains.{owner}.models"
            )
            imports[package].append(model)
        cls = namespaces[module]
        files[f"domains/{module}/__init__.py"] = (
            f'"""{name} gateway namespace."""\nfrom .api import {cls} as {cls}'
        )
        files[f"domains/{module}/api.py"] = domain.render(
            methods=group, imports=imports, class_name=cls
        )
    files["api.py"] = templates.get_template("api.py.jinja").render(
        methods=root, models=model_imports(root), namespaces=namespaces
    )
    files["registry.py"] = templates.get_template("registry.py.jinja").render(
        models=_models(*tables.values()), tables=tables, version=version, digest=digest
    )
    notifications, requests = tables["NOTIFICATIONS"], tables["SERVER_REQUESTS"]
    event_names = [title(name) for name in sorted(notifications)]
    files["events/notifications.py"] = templates.get_template(
        "notifications.py.jinja"
    ).render(
        models=_models(notifications, requests),
        variants=event_names,
        notifications=notifications,
        requests=requests,
    )
    names = sorted(
        [
            *event_names,
            "EventType",
            "ServerRequestType",
            "ServerHandlers",
            "GatewayEvent",
        ]
    )
    files["events/__init__.py"] = templates.get_template("events_init.py.jinja").render(
        names=names,
        exports=sorted([*names, "ApprovalRequest", "ClarifyRequest", "TurnEvent"]),
    )
    return files
