"""Generate and verify a typed client for the Hermes release you run."""

import argparse
import sys
from pathlib import Path

from .changes import contract_changes
from .failures import CodegenError
from .source import (
    LATEST,
    Provenance,
    contract_digest,
    download_contract,
    read_provenance,
    resolve_version,
)

_PROGRAM = "hermes-gateway-codegen"
_IN_SYNC = 0
_DRIFT = 1
_FAILED = 2


def main() -> None:
    """Run a command: exit 0 when in sync, 1 on drift and 2 on failure."""
    args = _parser().parse_args()
    try:
        status = args.run(args)
    except CodegenError as exc:
        _report(f"error: {exc}")
        status = _FAILED
    except ModuleNotFoundError as exc:
        _report(
            f"error: {exc.name} is missing. Install hermes-gateway-client[codegen] "
            "to generate or check a client"
        )
        status = _FAILED
    sys.exit(status)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog=_PROGRAM, description=__doc__)
    commands = parser.add_subparsers(required=True, metavar="COMMAND")

    generate = commands.add_parser("generate", help="Write the client to a package")
    generate.set_defaults(run=_generate)
    generate.add_argument(
        "--version",
        help="Hermes tag or commit, or 'latest'. Defaults to the version the "
        "package was generated from, and to the latest release for a new package",
    )

    check = commands.add_parser(
        "check", help="Fail if the package differs from what would be generated"
    )
    check.set_defaults(run=_check)

    diff = commands.add_parser(
        "diff", help="Show how the contract changed in another Hermes version"
    )
    diff.set_defaults(run=_diff)
    diff.add_argument(
        "--version", default=LATEST, help="Hermes tag or commit (default: latest)"
    )

    for command in (generate, check, diff):
        command.add_argument(
            "package", type=Path, help="Directory of the package, e.g. src/app/hermes"
        )
    for command in (generate, check):
        command.add_argument(
            "--contract", type=Path, help="Read the contract from a file, offline"
        )
    return parser


def _generate(args: argparse.Namespace) -> int:
    recorded = read_provenance(args.package)
    version = args.version or (recorded.version if recorded else LATEST)
    if args.contract is not None and version == LATEST:
        message = "--contract needs the --version the file belongs to"
        raise CodegenError(message)
    version = resolve_version(version)
    raw = _contract(args.contract, version)
    from .generator import write_client  # noqa: PLC0415 -- needs the codegen extra

    changed = write_client(raw, version, args.package)
    _report(f"{args.package}: Hermes {version}, {len(changed)} files changed")
    return _IN_SYNC


def _check(args: argparse.Namespace) -> int:
    recorded = _recorded(args.package)
    raw = _contract(args.contract, recorded.version)
    if contract_digest(raw) != recorded.digest:
        message = (
            f"The contract of Hermes {recorded.version} is not the one this package "
            f"was generated from. Run: {_PROGRAM} generate {args.package.as_posix()}"
        )
        raise CodegenError(message)
    from .generator import find_drift  # noqa: PLC0415 -- needs the codegen extra

    drift = find_drift(raw, recorded.version, args.package)
    if not drift:
        _report(f"{args.package}: in sync with Hermes {recorded.version}")
        return _IN_SYNC
    for line in drift:
        _report(line)
    _report(
        f"{args.package}: {len(drift)} files differ from Hermes {recorded.version}. "
        f"Run: {_PROGRAM} generate {args.package.as_posix()}"
    )
    return _DRIFT


def _diff(args: argparse.Namespace) -> int:
    recorded = _recorded(args.package)
    version = resolve_version(args.version)
    changes = contract_changes(
        download_contract(recorded.version), download_contract(version)
    )
    if not changes:
        _report(f"The contracts of Hermes {recorded.version} and {version} are equal.")
        return _IN_SYNC
    _report(f"## Hermes {recorded.version} -> {version}\n")
    _report("\n".join(changes).rstrip())
    return _DRIFT


def _recorded(package: Path) -> Provenance:
    recorded = read_provenance(package)
    if recorded is None:
        message = f"{package} contains no generated client"
        raise CodegenError(message)
    return recorded


def _contract(file: Path | None, version: str) -> bytes:
    if file is None:
        return download_contract(version)
    try:
        return file.read_bytes()
    except OSError as exc:
        message = f"Cannot read the contract: {exc}"
        raise CodegenError(message) from exc


def _report(text: str) -> None:
    sys.stdout.write(text + "\n")
