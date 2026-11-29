"""The generator as the projects that use it experience it: through its commands."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

from hermes_gateway_client.codegen.changes import contract_changes
from hermes_gateway_client.codegen.source import download_contract, read_provenance

LIBRARY = Path(__file__).parents[1] / "hermes_gateway_client"
IN_SYNC, DRIFT, FAILED = 0, 1, 2


def codegen(*arguments):
    command = [sys.executable, "-m", "hermes_gateway_client.codegen"]
    result = subprocess.run(
        [*command, *map(str, arguments)],
        capture_output=True,
        text=True,
        timeout=180,
        check=False,
    )
    return result.returncode, result.stdout + result.stderr


@pytest.fixture(scope="module")
def contract(tmp_path_factory):
    path = tmp_path_factory.mktemp("contract") / "contract.json"
    recorded = read_provenance(LIBRARY)
    assert recorded is not None
    path.write_bytes(download_contract(recorded.version))
    return path


@pytest.fixture(scope="module")
def package(tmp_path_factory, contract):
    package = tmp_path_factory.mktemp("project") / "acme" / "hermes"
    package.mkdir(parents=True)
    # An empty package marker is not handwritten code worth protecting.
    (package / "__init__.py").touch()
    (package.parent / "__init__.py").touch()
    status, output = codegen(
        "generate", package, "--version", "v0.23.5", "--contract", contract
    )
    assert status == IN_SYNC, output
    return package


def test_a_generated_package_stands_alone_under_its_own_name(package):
    program = (
        "import sys; sys.path.insert(0, sys.argv[1]);"
        "from acme.hermes import HermesGatewayClient;"
        "from acme.hermes.testing import FakeGateway;"
        "import acme.hermes.events, acme.hermes.local;"
        "print([m for m in sys.modules if m.startswith('hermes_gateway_client')])"
    )
    result = subprocess.run(
        [sys.executable, "-c", program, str(package.parents[1])],
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == "[]"


@pytest.mark.parametrize("command", [("check",), ("format", "--check")])
def test_generated_code_satisfies_the_strictest_ruff_settings(package, command):
    arguments = ["--isolated", "--line-length", "40", str(package)]
    if command == ("check",):
        arguments = ["--select", "ALL", *arguments]
    result = subprocess.run(
        [sys.executable, "-m", "ruff", *command, *arguments],
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert result.returncode == 0, result.stdout


def test_check_names_every_kind_of_drift_until_it_is_regenerated(package, contract):
    assert codegen("check", package, "--contract", contract)[0] == IN_SYNC
    modified = package / "facade.py"
    modified.write_text(modified.read_text("utf-8") + "# edited\n", "utf-8")
    (package / "sessions.py").unlink()
    obsolete = package / "domains" / "retired.py"
    obsolete.write_bytes((package / "errors.py").read_bytes())
    handwritten = package / "extension.py"
    handwritten.write_text("ANSWER = 42\n", "utf-8")

    status, output = codegen("check", package, "--contract", contract)
    assert status == DRIFT
    assert output.splitlines()[:3] == [
        f"obsolete: {obsolete.as_posix()}",
        f"modified: {modified.as_posix()}",
        f"missing: {(package / 'sessions.py').as_posix()}",
    ]
    assert "3 files differ" in output

    # Without --version, a package stays on the release it was generated from.
    assert codegen("generate", package, "--contract", contract)[0] == IN_SYNC
    assert codegen("check", package, "--contract", contract)[0] == IN_SYNC
    assert not obsolete.exists()
    assert handwritten.read_text("utf-8") == "ANSWER = 42\n"


def test_a_contract_that_changed_under_its_version_is_reported(package, tmp_path):
    other = tmp_path / "contract.json"
    other.write_text("{}", "utf-8")
    status, output = codegen("check", package, "--contract", other)
    assert status == FAILED
    assert "is not the one this package was generated from" in output


def test_handwritten_modules_are_never_overwritten(tmp_path, contract):
    package = tmp_path / "hermes"
    package.mkdir()
    (package / "client.py").write_text("ANSWER = 42\n", "utf-8")
    status, output = codegen(
        "generate", package, "--version", "v0.23.5", "--contract", contract
    )
    assert status == FAILED
    assert "conflicts with a handwritten file" in output
    assert [path.name for path in package.iterdir()] == ["client.py"]


def test_an_unsupported_release_leaves_nothing_behind(tmp_path, contract):
    older = json.loads(contract.read_bytes())
    del older["x-canonical-methods"]
    schemas = older["components"]["schemas"]
    schemas.pop("CanonicalSubmitResult")
    path = tmp_path / "contract.json"
    path.write_text(json.dumps(older), "utf-8")
    package = tmp_path / "hermes"
    status, output = codegen(
        "generate", package, "--version", "v0.22.1", "--contract", path
    )
    assert status == FAILED
    assert "does not define CanonicalSubmitResult" in output
    assert "v0.23.1" in output
    assert not package.exists()


@pytest.mark.parametrize(
    ("method", "name"),
    [
        pytest.param("sessions.list", "sessions", id="instance attribute"),
        pytest.param("capabilities.list", "capabilities", id="class attribute"),
        pytest.param("events.list", "events", id="method"),
        pytest.param("call_untyped", "call_untyped", id="root method"),
        pytest.param("ping.status", "ping", id="root method of the contract"),
    ],
)
def test_names_that_would_shadow_a_client_member_are_refused(
    tmp_path, contract, method, name
):
    extended = json.loads(contract.read_bytes())
    (ping,) = (entry for entry in extended["methods"] if entry["name"] == "ping")
    extended["methods"].append({**ping, "name": method})
    path = tmp_path / "contract.json"
    path.write_text(json.dumps(extended), "utf-8")
    package = tmp_path / "hermes"
    status, output = codegen(
        "generate", package, "--version", "v0.23.5", "--contract", path
    )
    assert status == FAILED
    assert output.rstrip().endswith(f"on the client: {name}")
    assert not package.exists()


def test_a_directory_without_a_client_cannot_be_checked(tmp_path):
    status, output = codegen("check", tmp_path)
    assert status == FAILED
    assert "contains no generated client" in output


def described(**schemas):
    reference = {"$ref": "#/components/schemas/Params"}
    method = {"params": [{"schema": reference}], "result": {"schema": reference}}
    names = schemas.pop("names")
    contract = {
        "methods": [{"name": name, **method} for name in names],
        "components": {"schemas": schemas},
    }
    return json.dumps(contract).encode()


def test_changes_list_what_moved_on_the_wire_and_ignore_wording():
    item = {"type": "string", "description": "An item"}
    nested = {"properties": {"item": {"$ref": "#/components/schemas/Item"}}}
    before = described(names=["a", "b"], Params=nested, Item=item)
    reworded = described(
        names=["a", "b"], Params=nested, Item={**item, "description": "One"}
    )
    assert contract_changes(before, reworded) == []

    # The change sits in a schema that the methods only reach through a reference.
    after = described(names=["b", "c"], Params=nested, Item={"type": "integer"})
    assert contract_changes(before, after) == [
        "### Methods",
        "",
        "- removed `a`",
        "- added `c`",
        "- changed `b`: params (~item), result (~item)",
        "",
    ]


def test_changes_follow_recursive_schemas():
    tree = {"properties": {"child": {"$ref": "#/components/schemas/Params"}}}
    assert contract_changes(*[described(names=["a"], Params=tree)] * 2) == []
