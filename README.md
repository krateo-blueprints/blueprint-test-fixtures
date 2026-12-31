# blueprint-test-fixtures

Test charts. Not blueprints: nothing here is listed in a catalogue.

## What is this

`test-critical-action`: test chart for critical actions. It renders one ConfigMap that carries its blueprint contract and a note. Versions 0.1.x declare two critical actions; version 0.2.0 declares none.

## Install

```sh
helm template test oci://ghcr.io/krateo-blueprints/charts/test-critical-action --version 0.1.0
```

## Configure

One value, `note`, a short text: see [configuration](docs/configuration.md). `blueprintContract` is the contract itself, not a setting.

## Examples

See [basic](examples/basic/README.md).

## Docs

- [index](docs/index.md)
- [overview](docs/overview.md)
- [usage](docs/usage.md)
- [api](docs/api.md)

## Develop & release

Lint runs on every pull request. A plain `X.Y.Z` tag on `main` publishes the chart: see [release](docs/release.md).
