"""Generate the typed API from an immutable Hermes OpenRPC revision."""

import argparse
from pathlib import Path
from urllib.request import urlopen

from .generator import generate

VERSION = "5db6268e3ecb67fc1ff5a0d9be905228612ec519"
CONTRACT = "apps/shared/src/gateway-contract.openrpc.json"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default=VERSION, help="Hermes tag or commit")
    parser.add_argument(
        "--contract", type=Path, help="Read a local copy of the contract"
    )
    parser.add_argument(
        "--output", type=Path, default=Path("hermes_gateway_client/_generated")
    )
    parser.add_argument(
        "--check", action="store_true", help="Fail if the checked-in sources differ"
    )
    args = parser.parse_args()
    if args.contract:
        raw = args.contract.read_bytes()
    else:
        url = f"https://raw.githubusercontent.com/NousResearch/hermes-agent/{args.version}/{CONTRACT}"
        with urlopen(url, timeout=30) as response:
            raw = response.read()
    generate(raw, args.version, args.output, check=args.check)
