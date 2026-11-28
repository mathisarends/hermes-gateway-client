"""Generate the typed API from an immutable Hermes OpenRPC revision."""

import argparse
from pathlib import Path
from urllib.request import urlopen

from .generator import generate

_VERSION = "5db6268e3ecb67fc1ff5a0d9be905228612ec519"
_CONTRACT = "apps/shared/src/gateway-contract.openrpc.json"
_REPOSITORY = "https://raw.githubusercontent.com/NousResearch/hermes-agent"
_DOWNLOAD_TIMEOUT_SECONDS = 30


def main() -> None:
    """Run the generator from the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default=_VERSION, help="Hermes tag or commit")
    parser.add_argument(
        "--contract", type=Path, help="Read a local copy of the contract"
    )
    parser.add_argument("--output", type=Path, default=Path("hermes_gateway_client"))
    parser.add_argument(
        "--check", action="store_true", help="Fail if the checked-in sources differ"
    )
    args = parser.parse_args()
    if args.contract:
        raw = args.contract.read_bytes()
    else:
        url = f"{_REPOSITORY}/{args.version}/{_CONTRACT}"
        with urlopen(url, timeout=_DOWNLOAD_TIMEOUT_SECONDS) as response:  # noqa: S310 -- fixed https origin
            raw = response.read()
    generate(raw, args.version, args.output, check=args.check)
