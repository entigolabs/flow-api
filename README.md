# Entigo Flow API

> [!WARNING]
> This repository is experimental and not production ready. APIs and generated SDKs can change or break without notice.

OpenAPI specifications for Entigo Flow, and the Go and TypeScript SDKs generated from them.

The specifications are in [`openapi/`](openapi). Every push to `main` joins them into one document, generates the SDKs with [OpenAPI Generator](https://openapi-generator.tech) and publishes both.

## Go

```sh
go get github.com/entigolabs/flow-api/flowapi@latest
```

```go
import "github.com/entigolabs/flow-api/flowapi"
```

The generated code is not on any branch. Each release is a separate commit, reachable only through its `flowapi/v*` tag.

## TypeScript

The package is published to GitHub Packages, which requires a [personal access token](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-npm-registry) with the `read:packages` scope, even for public packages. Configure it in your user-level `~/.npmrc`, not in the project:

```ini
@entigolabs:registry=https://npm.pkg.github.com
//npm.pkg.github.com/:_authToken=<token>
```

```sh
npm install @entigolabs/flow-api@latest
```

## Generating locally

Requires Node.js 22.13 or newer and Java 11 or newer.

```sh
npm ci
npx @redocly/cli join openapi/*-spec.yaml -o out/openapi.yaml
curl -o openapi-generator-cli.jar https://repo1.maven.org/maven2/org/openapitools/openapi-generator-cli/7.29.0/openapi-generator-cli-7.29.0.jar
java -jar openapi-generator-cli.jar generate -c config-go.yaml --openapi-normalizer REF_AS_PARENT_IN_ALLOF=true
java -jar openapi-generator-cli.jar generate -c config-typescript.yaml --openapi-normalizer REF_AS_PARENT_IN_ALLOF=true
```

The SDKs are written to `out/go/flowapi` and `out/typescript`.

## License

This repository is licensed under [AGPL-3.0](LICENSE). The published Go and TypeScript SDKs are licensed under [Apache-2.0](templates/LICENSE).
