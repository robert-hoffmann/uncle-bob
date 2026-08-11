# Repository Go Workflows

Use this reference to resolve a repository's actual Go module, build, and
validation truth before recommending commands or tooling.

It should help the agent inspect local reality, not hardcode one repository's
workflow into a distributable skill.

## Module and Version Baseline

Inspect the target repository for:

1. the `go` directive (language floor) and optional `toolchain` directive in
   `go.mod`
2. `go.work` workspaces and their member modules for multi-module repos
3. whether the repo is an application, a library, a CLI tool, or a mixed
   workspace
4. the active golangci-lint config location, if any
5. build tags, cgo usage, and platform constraints that change what compiles
6. `go generate` usage and how generator tools are pinned

## Enforced Validation Baseline

Treat the repository's wired checks as the real baseline.
Inspect task runners, Makefiles, CI, and pre-commit hooks for the actual
Go-oriented gates.

Common examples:

1. `gofmt` or `gofumpt` formatting checks
2. `go vet` or golangci-lint runs
3. targeted or full `go test` commands, with or without `-race`
4. `govulncheck` or dependency scanning
5. build matrix checks across platforms or Go versions

## Not Yet Repository-Wired

Recommend extra tools only as explicit gaps when they are not already wired
into the repository.

Typical examples:

1. `golangci-lint`
2. `govulncheck`
3. race-enabled test runs in CI

When advising users inside any repository:

1. treat the detected `go` directive as the shipping constraint even when
   official docs describe newer features
2. recommend missing tools as improvements, not as if they were already part
   of the enforced baseline
3. keep guidance consistent with the repo's actual workload instead of
   assuming a service-backend shape
4. do not recommend parser-incompatible newer syntax or standard library APIs
   as if they were currently shippable below the module floor

## Practical Command Patterns

Use the command shape that matches the target repository's tooling.

Recommended resolution order:

1. a repo wrapper such as `task`, `make`, or another documented helper
   entrypoint
2. direct `go` toolchain commands (`go build ./...`, `go vet ./...`,
   `go test ./...`) scoped to touched packages first
3. lint and scan commands (`golangci-lint run`, `govulncheck ./...`) only
   after confirming they are installed or wired locally

Scoping guidance:

1. start with the touched packages (`go test ./pkg/...`) before running the
   full module
2. add `-race` when concurrency was touched
3. use `-run` and `-count=1` for targeted, cache-bypassing test iterations

## Starter Scaffolding

This skill ships a reusable golangci-lint starter profile and helper:

1. `assets/golangci-template/.golangci.yml`
2. `scripts/scaffold_golangci.py`

Use them only when a target repository wants this lint baseline and does not
already have active golangci-lint config. Adapt the copied file to local repo
truth after scaffolding.

## Packaging and Release Guidance

Because adopting repositories range from libraries to services to CLI tools:

1. keep `main` packages thin; put logic in importable packages so it stays
   testable
2. use `internal/` to keep implementation details out of the public API
3. for released tools, prefer reproducible builds and version stamping via
   `-ldflags` or build info rather than hand-edited version constants
4. align generated Go with the active lint rule set, including error checking
   and modernization rules
