"""Locate the contract a client is generated from."""

import ast
import hashlib
from dataclasses import dataclass
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import urlopen

from .failures import CodegenError

LATEST = "latest"
_PROVENANCE_MODULE = "contract.py"
_REPOSITORY = "NousResearch/hermes-agent"
_CONTRACT = "apps/shared/src/gateway-contract.openrpc.json"
_TIMEOUT_SECONDS = 30
_NOT_FOUND = 404


@dataclass(frozen=True)
class Provenance:
    """The Hermes revision and contract hash recorded in a generated client."""

    version: str
    digest: str


def contract_digest(raw: bytes) -> str:
    """Hash the contract bytes the way a generated client records them."""
    return hashlib.sha256(raw).hexdigest()


def read_provenance(package: Path) -> Provenance | None:
    """Read what a package was generated from, or None if nothing is generated."""
    module = package / _PROVENANCE_MODULE
    if not module.is_file():
        return None
    values: dict[str, object] = {}
    for node in ast.parse(module.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            values[node.targets[0].id] = ast.literal_eval(node.value)
    version, digest = values.get("HERMES_VERSION"), values.get("CONTRACT_SHA256")
    if not isinstance(version, str) or not isinstance(digest, str):
        message = f"{module} does not name the Hermes revision it belongs to"
        raise CodegenError(message)
    return Provenance(version, digest)


def resolve_version(version: str) -> str:
    """Replace "latest" with the tag of the newest Hermes release."""
    if version != LATEST:
        return version
    # The release page redirects to its tag and, unlike the API, has no rate limit.
    _, url = _fetch(f"https://github.com/{_REPOSITORY}/releases/latest")
    marker = "/releases/tag/"
    if marker not in url:
        message = f"Cannot determine the latest Hermes release from {url}"
        raise CodegenError(message)
    return url.rpartition(marker)[2]


def download_contract(version: str) -> bytes:
    """Download the contract published with a Hermes tag, branch or commit."""
    revision = quote(version, safe="/")
    origin = f"https://raw.githubusercontent.com/{_REPOSITORY}"
    raw, _ = _fetch(f"{origin}/{revision}/{_CONTRACT}")
    return raw


def _fetch(url: str) -> tuple[bytes, str]:
    try:
        with urlopen(url, timeout=_TIMEOUT_SECONDS) as response:  # noqa: S310 -- fixed https origins
            return response.read(), response.url
    except HTTPError as exc:
        message = f"{url} answered HTTP {exc.code}"
        if exc.code == _NOT_FOUND:
            message = f"This Hermes revision publishes no gateway contract: {url}"
        raise CodegenError(message) from exc
    except (URLError, TimeoutError) as exc:
        message = f"Cannot download {url}: {exc}"
        raise CodegenError(message) from exc
