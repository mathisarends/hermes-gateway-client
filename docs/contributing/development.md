# Development

```console
uv run pre-commit install
uv run pre-commit run --all-files
uv run ruff check
uv run ruff format --check
uv run --extra codegen ty check
uvx --python 3.12 --from smelt-cli==0.21.0 smelt check --fail-on warning
uv run --extra codegen pytest
uv run --extra codegen hermes-gateway-codegen check hermes_gateway_client
```

Each RPC namespace has its own package. For example, `hermes_gateway_client/domains/agents/methods.py` defines `AgentsMethods`, and `domains/agents/models.py` contains its request and result types. Types used by several namespaces live in `hermes_gateway_client.domains.models`. For example, import `CanonicalSessionRef` from there. Request models reject unknown fields and incoming models retain them. Generated declarations keep explicit field metadata for constraints, aliases, and contract-specific titles. Jinja templates in `hermes_gateway_client/codegen/templates/` define the RPC methods and event classes. Each generated method names its request and result model, so the SDK needs no central method registry. Ruff runs with every rule selected on generated and handwritten Python; `pyproject.toml` lists each exception with its reason. ty checks the types. Smelt enforces the package boundaries, import graph, visibility and naming conventions declared in `smelt.yml`. Its skill for coding agents lives in `.agents/skills/smelt`; refresh it with `smelt skill install --force` after upgrading Smelt. Smelt runs on a separate Python 3.12 interpreter so the client can still run on Python 3.11.

To move the library to another release, run `hermes-gateway-codegen generate hermes_gateway_client --version TAG`. [CI](../../.github/workflows/ci.yml) fails if the checked-in bindings differ from the pinned contract. A weekly [upstream check](../../.github/workflows/upstream.yml) fails when a new Hermes release changes the contract.

The live tests run every example against a real gateway. It uses a temporary home, a loopback model and a dead proxy, so it has no access to your Hermes data or the internet. To run them, point them at a Hermes installation:

```console
HERMES_EXECUTABLE=path/to/hermes HERMES_VERSION=v0.23.5 uv run --extra codegen pytest tests/live
```
