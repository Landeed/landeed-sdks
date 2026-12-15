# Landeed SDKs

Official client libraries for the [Landeed Developer API](https://web.landeed.com/developers/docs):
order Indian land records, encumbrance certificates and property documents from code.

| Language | Install | Docs |
|---|---|---|
| Python | `pip install landeed` | [python/](python/README.md) |
| TypeScript / JavaScript | `npm install @landeed/sdk` | [typescript/](typescript/README.md) |
| Java / Kotlin | `com.landeed:landeed-java` (Maven Central) | [java/](java/README.md) |
| Go | `go get github.com/Landeed/landeed-sdks/go` | [go/](go/README.md) |
| C# / .NET | `dotnet add package Landeed` | [dotnet/](dotnet/README.md) |
| PHP | `composer require landeed/landeed-php` | [php/](php/README.md) |
| Ruby | `gem install landeed` | [ruby/](ruby/README.md) |
| Rust | `cargo add landeed` | [rust/](rust/README.md) |

Until the first stable release, every SDK is a pre-release (`1.0.0-alpha.N`), which package managers
install only when asked; each language's README says how.

## Versioning

Every SDK is generated from the same OpenAPI schema ([openapi.json](openapi.json)) and released
together at the same version ([VERSION](VERSION)), following [semantic versioning](https://semver.org):

- a **patch** release changes documentation or packaging only;
- a **minor** release adds endpoints, models or optional fields;
- a **major** release removes or renames something, or makes something required. The major
  version also follows the API's own version.

[scripts/schema_bump.py](scripts/schema_bump.py) decides the level from the schema change, and CI
fails a pull request whose VERSION is too low for it. Each [release](https://github.com/Landeed/landeed-sdks/releases)
lists what changed.

## How it works

- `scripts/generate.sh [--schema URL|PATH] [language ...]` regenerates the SDKs from `openapi.json`
  and `VERSION`. Generated code is committed, and CI fails when it differs from what the schema
  generates, so nobody edits it by hand.
- Every day, a workflow fetches the live schema. When it changed, it bumps VERSION, regenerates
  every SDK and opens a "Release <version>" pull request.
- Merging a change to VERSION releases every SDK: PyPI, npm, Maven Central, NuGet, RubyGems and
  crates.io from GitHub Actions, and the tags `v<version>` (Packagist) and `go/v<version>` (Go).

Generating needs Docker, Python 3.11+, `uv`, Node and Go; building and testing each SDK needs only
its own toolchain. Bug reports about the SDKs or the API are welcome as issues.

## Licence

MIT, see [LICENSE](LICENSE).
