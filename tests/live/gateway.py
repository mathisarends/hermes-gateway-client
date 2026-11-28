"""Run a real Hermes gateway that can reach neither the user's data nor the internet."""

import os
import subprocess
import time
from collections.abc import Generator
from contextlib import contextmanager
from pathlib import Path

from .model import MODEL

_BOOT_SECONDS = 240
_COMMAND_SECONDS = 60
# Only what a process needs to start; no credentials reach the gateway.
_INHERITED = frozenset(
    {"PATH", "SYSTEMROOT", "COMSPEC", "PATHEXT", "SYSTEMDRIVE", "WINDIR", "LANG"}
)
_CONFIG = """\
_config_version: 12
model:
  provider: custom
  base_url: http://127.0.0.1:{port}/v1
  default: {model}
  context_length: 128000
approvals:
  mode: manual
memory:
  memory_enabled: false
  user_profile_enabled: false
updates:
  check: false
"""


def isolated_environment(home: Path, hermes: Path, model_port: int) -> dict[str, str]:
    """Write a fresh home and return the environment that confines Hermes to it."""
    # Hermes guards the default location, ~/.hermes, against being used by tests.
    hermes_home = home / "profile"
    temp = home / "tmp"
    for directory in (hermes_home, temp, home / "local", home / "roaming"):
        directory.mkdir(parents=True)
    config = _CONFIG.format(port=model_port, model=MODEL)
    (hermes_home / "config.yaml").write_text(config, encoding="utf-8")
    (hermes_home / ".env").write_text("OPENAI_API_KEY=sk-stub\n", encoding="utf-8")
    inherited = {k: v for k, v in os.environ.items() if k.upper() in _INHERITED}
    # Nothing listens on the discard port, so every request beyond loopback fails.
    nowhere = "http://127.0.0.1:9"
    return inherited | {
        "PATH": f"{hermes.parent}{os.pathsep}{os.environ['PATH']}",
        "HOME": str(home),
        "USERPROFILE": str(home),
        "LOCALAPPDATA": str(home / "local"),
        "APPDATA": str(home / "roaming"),
        "XDG_RUNTIME_DIR": str(temp),
        "TMPDIR": str(temp),
        "TEMP": str(temp),
        "TMP": str(temp),
        "HERMES_HOME": str(hermes_home),
        "HERMES_DIAGNOSTICS_BASE_URL": nowhere,
        "HTTP_PROXY": nowhere,
        "HTTPS_PROXY": nowhere,
        "ALL_PROXY": nowhere,
        "NO_PROXY": "127.0.0.1,localhost",
        "PYTHONUTF8": "1",
        "PYTHONUNBUFFERED": "1",
        "NO_COLOR": "1",
    }


@contextmanager
def running_gateway(hermes: Path, env: dict[str, str], log: Path) -> Generator[None]:
    """Serve the isolated home until the context ends."""
    with log.open("wb") as output:
        process = subprocess.Popen(
            [hermes, "gateway", "run"],
            env=env,
            cwd=env["HOME"],
            stdin=subprocess.DEVNULL,
            stdout=output,
            stderr=subprocess.STDOUT,
        )
        try:
            _wait_until_attachable(hermes, env, process, log)
            yield
        finally:
            _hermes(hermes, env, "gateway", "stop")
            try:
                process.wait(_COMMAND_SECONDS)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(_COMMAND_SECONDS)


def _wait_until_attachable(
    hermes: Path, env: dict[str, str], process: subprocess.Popen[bytes], log: Path
) -> None:
    deadline = time.monotonic() + _BOOT_SECONDS
    while process.poll() is None and time.monotonic() < deadline:
        if _hermes(hermes, env, "gateway", "attach", "--json") == 0:
            return
        time.sleep(2)
    tail = log.read_text(encoding="utf-8", errors="replace")[-4000:]
    message = f"The gateway did not become attachable:\n{tail}"
    raise RuntimeError(message)


def _hermes(hermes: Path, env: dict[str, str], *arguments: str) -> int:
    return subprocess.run(
        [hermes, *arguments],
        env=env,
        cwd=env["HOME"],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        timeout=_COMMAND_SECONDS,
        check=False,
    ).returncode
