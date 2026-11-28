import os
import shutil
import subprocess
import sys
import threading
from pathlib import Path

import pytest

from .gateway import isolated_environment, running_gateway
from .model import loopback_model

ROOT = Path(__file__).parents[2]


@pytest.fixture(scope="session")
def hermes():
    """Locate the Hermes executable under test, which is never found implicitly."""
    executable = os.environ.get("HERMES_EXECUTABLE")
    if not executable:
        pytest.skip("set HERMES_EXECUTABLE and HERMES_VERSION to run the live tests")
    return Path(executable).absolute()


@pytest.fixture(scope="session")
def application(hermes, tmp_path_factory):  # noqa: ARG001 -- skips without Hermes
    """Copy the example application and generate its client for that Hermes."""
    directory = tmp_path_factory.mktemp("application")
    example = ROOT / "examples" / "generated_client" / "src" / "stock_desk"
    package = directory / "stock_desk"
    shutil.copytree(example, package, ignore=shutil.ignore_patterns("hermes"))
    command = [sys.executable, "-m", "hermes_gateway_client.codegen", "generate"]
    version = os.environ["HERMES_VERSION"]
    subprocess.run(
        [*command, str(package / "hermes"), "--version", version],
        cwd=ROOT,
        check=True,
        timeout=180,
    )
    # The examples name the library, so the same client also answers to that name.
    shutil.copytree(package / "hermes", directory / "hermes_gateway_client")
    return directory


@pytest.fixture(scope="session")
def environment(hermes, application, tmp_path_factory):
    home = tmp_path_factory.mktemp("home")
    model = loopback_model()
    threading.Thread(target=model.serve_forever, daemon=True).start()
    env = isolated_environment(home, hermes, model.server_port)
    with running_gateway(hermes, env, home / "gateway.log"):
        yield env | {"PYTHONPATH": str(application)}
    model.shutdown()


@pytest.fixture
def run(environment, tmp_path):
    """Run a Python program next to the gateway and return what it printed."""

    def execute(*arguments: str) -> str:
        result = subprocess.run(
            [sys.executable, *arguments],
            env=environment,
            cwd=tmp_path,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=120,
            check=False,
        )
        assert result.returncode == 0, result.stderr
        return result.stdout

    return execute
