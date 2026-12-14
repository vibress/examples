# Vibress examples

Developer integration examples · أمثلة التطوير والتكامل

**Status:** Reserved foundation; not a released product.

Own small version-pinned examples using public APIs, SDKs and documented extension contracts.

Read the [scope and entry gates](docs/SCOPE.md).

## Ecosystem

- [Core](https://github.com/vibress/vibress) — authoritative implementation and release assets.
- [Core releases](https://github.com/vibress/vibress/releases) — select an explicitly supported version.
- [Core self-hosting](https://github.com/vibress/vibress/blob/main/docs/deployment/SELF_HOSTING.md)
- [Security reporting](SECURITY.md) · [Contributing](CONTRIBUTING.md)

No download URL, package name, install command or compatibility claim is advertised as available until the corresponding artifact has been authorized and verified. This repository foundation does not authorize publication.

## بالعربية

أمثلة التطوير والتكامل. هذا المستودع في مرحلة التأسيس؛ لا يمثل إصدارًا متاحًا للتثبيت. المصدر الأساسي للتنفيذ والإصدارات هو مستودع Core.

## License

Proposed MIT license: see [LICENSE.proposed](LICENSE.proposed). Adoption and publication require the repository owner's decision.

## Public API example

See [read-only health and content integration](docs/PUBLIC_API.md). No live service or credentials are needed for fixture tests.

## External application example

See [External CRM consumer reference](examples/external-crm-consumer/README.md) (imported from `vibress/vibress` @ `9b45e0278845c80448744e3a3926ef91d0acdab7`), demonstrating the public `@vibress/platform-kernel` boundary without private Core imports.
