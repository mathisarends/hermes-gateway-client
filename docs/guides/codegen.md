# Generate a client for your Hermes release

Run the generator from an environment of its own. It is not a dependency of your project:

```console
alias codegen='uvx --from "hermes-gateway-client[codegen] @ git+https://github.com/mathisarends/hermes-gateway-client@REVISION" hermes-gateway-codegen'

codegen generate src/app/hermes --version v0.23.4
```

This writes a self-contained package that you commit. Import it as `from app.hermes import HermesGatewayClient`. It has the same API as this library, needs only `pydantic` and `websockets`, and works under any package name.

| Command | Purpose | Exit status |
| --- | --- | --- |
| `generate DIR --version V` | Write the client for a Hermes tag, commit or `latest`. Without `--version`, keep the release the package was generated from. | 0, or 2 on failure |
| `check DIR` | Verify that the package is exactly what would be generated. | 0 in sync, 1 on drift, 2 on failure |
| `diff DIR --version V` | List what changed on the wire in another release, by default the latest. | 0 equal, 1 different, 2 on failure |

Pass `--contract FILE` to `generate` and `check` to work offline. The package records its release and the SHA-256 hash of the contract in `contract.py`, so `check` needs no configuration. Generated modules are exempt from Ruff. The generator replaces only modules it wrote itself, and it imports the new client before it changes any file.

Supported releases start at v0.23.1, the first one with `hermes gateway attach`. The generator refuses a contract that lacks something the client needs or whose names would shadow a member of the client.

To detect drift in the CI of your project, run the same commands with the same pinned `REVISION`:

```yaml
- uses: astral-sh/setup-uv@v7
- run: uv tool install "hermes-gateway-client[codegen] @ git+https://github.com/mathisarends/hermes-gateway-client@REVISION"
- run: hermes-gateway-codegen check src/app/hermes
```

Run `hermes-gateway-codegen diff src/app/hermes` on a schedule to learn about new releases.
