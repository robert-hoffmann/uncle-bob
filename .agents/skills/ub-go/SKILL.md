---
name: ub-go
description: Use this skill for Go code, modules, tests, and tooling. Apply it when the task involves Go files, go.mod or go.work, goroutines and channels, context propagation, error wrapping, interfaces or generics, golangci-lint, go vet, table-driven tests, or Go application and repository logic.
---

# UB Go

## Overview

Use this skill to enforce latest stable Go modern defaults: module-faithful
builds, small consumer-side interfaces, wrapped errors, context-first
concurrency, and repository-truth validation.

Generate modern patterns for new code and refactor legacy patterns
incrementally when touching existing code.

Write against the module's declared Go language version, but structure code so
it can move cleanly toward newer stable releases instead of accumulating
compatibility layers.

## When Not To Use

- Do not use this skill for workflow intake, sprint planning, or resumable
  initiative orchestration; defer that to `ub-workflow`.
- Do not use this skill as the primary surface when the main problem is owned
  by a non-Go workflow, documentation, or framework skill.
- Do not use this skill as a generic documentation-normalization layer when the
  main task is Markdown structure or documentation quality rather than Go
  implementation.

## Bundled Assets

This skill ships a reusable golangci-lint starter under `assets/` and a
deterministic helper under `scripts/`.

Use them when a repository wants the same lint baseline but does not yet have
an active golangci-lint config of its own.

## Load References On Demand

- Read `../ub-authoring/references/authoring-conventions.md` when adjusting
  shared routing guidance, output structure, or cross-skill authoring
  conventions.
- Load and apply `references/go-standards.md` for canonical Go rules and
  toolchain policy.
- Load and apply `references/repository-go-workflows.md` for resolving the
  target repository's actual Go validation and build-tooling baseline.
- Load `references/golangci-config-resolution.md` when golangci-lint config
  discovery, adaptation points, or scaffolding behavior matters.
- Use `scripts/scaffold_golangci.py` with `assets/golangci-template/` when a
  target repository needs a deterministic golangci-lint starter instead of ad
  hoc config rewriting.

## Skill Coordination

- Co-load this skill with `ub-quality` for cross-language structure,
  readability, and decision-analysis baselines.
- Defer planning artifacts and resumable delivery to `ub-workflow` when the Go
  change itself needs them.

## Forward-Compatibility Contract

- Implement for the module's actual declared Go language version and library
  floor.
- Bias design toward the next stable upgrade path rather than preserving
  older-version behavior by default.
- Do not emit syntax or standard library APIs that the module's declared Go
  version cannot compile.
- Add build-tag guarded fallbacks or compatibility shims only when an explicit
  support contract or staged migration plan requires them.

## Core Workflow

1. Detect runtime and tooling truth from project files (`go.mod`, `go.work`,
   CI, task wrappers, existing lint configs).
2. Confirm the Go version contract (`go` directive, optional `toolchain`
   directive) before proposing implementation.
3. Compare official guidance, repo truth, and observed code reality for
   non-trivial or version-sensitive recommendations.
4. Surface `OFFICIAL_CONFLICT` when authoritative sources, repo truth, or live
   code reality materially disagree on a non-trivial recommendation.
5. Surface `UNVERIFIED` when a non-trivial claim could not be confirmed in
   official sources after targeted research.
6. Propose at least two viable implementation paths for non-trivial Go work,
   with concise pros/cons.
7. Choose the simplest path that satisfies correctness, maintainability, and
   project constraints.
8. Write or adjust tests first for behavior changes.
9. Implement minimal changes to pass tests, then refactor while preserving
   behavior and boundaries.
10. Run repository-configured validation after modifying Go code, starting
    with the smallest relevant scope.
11. Report outcomes, bounded exceptions, any conflict or uncertainty
    disclosures, and missing tooling gaps that materially reduce confidence.
12. If a repository wants this lint baseline but has no active golangci-lint
    config yet, scaffold the bundled starter and explain the required
    repo-local adaptations instead of embedding policy in prose.

## Version & Research Policy

- Target the latest stable release of Go for guidance, but implement against
  the module's actual declared version contract.
- Detect the project's actual Go version from `go.mod`, `go.work`, CI
  configuration, and container or CI images.
- Use web search to verify current best practices, API availability, and
  migration guidance against official Go documentation and release notes.
- Treat repo truth as the gold implementation standard when deciding what can
  actually ship without breaking the current project.
- Treat official Go docs as the preferred guidance baseline for
  forward-looking design and migration-ready patterns.
- If official guidance and repo truth diverge materially on a non-trivial
  recommendation, surface `OFFICIAL_CONFLICT`, implement the repo-safe path,
  and explain the forward migration path.
- If a non-trivial claim cannot be confirmed in official sources after
  targeted research, mark it `UNVERIFIED` or avoid presenting it as settled
  guidance.
- Keep conflict and uncertainty disclosure scoped to non-trivial,
  version-sensitive, or contested guidance rather than trivial edits.
- Do not generate syntax or standard library behavior only available in
  unreleased Go versions unless the user explicitly requests it.
- When the module's declared version is behind latest stable, note the version
  gap, recommend an upgrade path, and prefer patterns that will survive that
  upgrade cleanly.
- Inspect the host repository's `AGENTS.md` or equivalent instructions when
  present for project-specific version policy and tooling; do not assume it
  contains this catalog's defaults.
- Do not hardcode version numbers in generated guidance; keep recommendations
  evergreen.

## Freshness Review

- Volatility: high
- Review recommendation: review on touch and during periodic maintenance,
  targeting a quarterly rhythm when practical.
- Trigger signals: Go release changes, standard library additions that replace
  common third-party helpers, lint tooling major versions, or repository
  validation changes that alter the real enforced baseline.
- Enforcement: advisory only; freshness should highlight review targets
  without pretending missing lint or test wiring is automatically a blocker in
  every adopting repository.
- Stable core: module-faithful builds, wrapped errors, context-first
  concurrency, table-driven tests, and repository-truth validation remain the
  durable baseline even when tooling preferences evolve.

## Implementation Rules

### Modules and Builds

- Treat `go.mod` as the source of truth for the module path, Go language
  version, and dependency floor.
- Use `go.work` workspaces for multi-module local development instead of
  `replace` directives left in committed `go.mod` files.
- Keep `go mod tidy` clean; do not commit unused requirements.
- Keep generated code marked and reproducible via `go generate` with pinned
  tool versions.

### Typing and API Design

- Define interfaces where they are consumed, not where types are implemented;
  keep them small.
- Accept interfaces and return concrete types in exported APIs when practical.
- Use `any` instead of `interface{}` in new code.
- Use generics to remove real duplication in data structures and algorithms;
  do not use them to abstract speculatively.
- Prefer standard library generic helpers (`slices`, `maps`, `cmp`) over
  hand-rolled loops or third-party equivalents when the module floor provides
  them.
- Keep zero values useful; design structs so their zero value is valid or
  provide a constructor.

### Error Handling

- Wrap errors with `fmt.Errorf("...: %w", err)` and inspect with `errors.Is`
  and `errors.As`; aggregate with `errors.Join` when multiple failures matter.
- Choose sentinel errors or typed errors deliberately and keep them part of
  the documented API contract.
- Reserve `panic` for programmer errors and unrecoverable invariants; never
  use it for expected failure paths in libraries.
- Return early on errors; keep the happy path at minimal indentation.

### Concurrency

- Pass `context.Context` as the first parameter of request-scoped and
  long-running functions; propagate cancellation and deadlines.
- Prefer structured concurrency helpers such as `errgroup` over hand-managed
  `sync.WaitGroup` plus error plumbing.
- Make goroutine lifetimes explicit; every goroutine needs a clear owner and a
  clear exit condition to avoid leaks.
- Choose channels for ownership transfer and signaling, mutexes for simple
  shared state; do not mix both around the same state.
- Run tests with the race detector when concurrency is touched.

### Observability and Logging

- Prefer `log/slog` structured logging with explicit levels and key-value
  context in new code.
- Log decisions and failures with actionable context, not noise.

### Testing

- Use table-driven tests with subtests (`t.Run`) as the default shape.
- Use `t.Parallel()` where tests are independent, and testing helpers such as
  `t.Setenv`, `t.TempDir`, and `t.Cleanup` instead of manual setup/teardown.
- Add fuzz targets for parser-like and boundary-decoding functions when the
  repository already embraces fuzzing.
- Keep unit tests fast and hermetic; push external systems behind interfaces.

### Post-Edit Validation Contract

- After generating or modifying Go code, run the repository-configured checks
  that are relevant to the touched scope.
- Minimum expectation: `gofmt` (or the repo formatter), `go vet`, and targeted
  `go test` coverage when tests exist or behavior changed; run golangci-lint
  when configured.
- Start narrow (touched packages, targeted tests) and widen only when failures
  indicate broader impact.
- Fix newly introduced lint/vet/test failures before finalizing when they are
  within the task scope.
- If a configured check cannot be run, state exactly why it was skipped or
  blocked.

Repository truth note:

- Detect the host repository's actual format, lint, and test baseline before
  presenting a command or gate as established truth.
- golangci-lint and `govulncheck` are often strong recommendations for
  Go-heavy repos, but present them as active gates only when the host
  repository has actually wired them.
- If lint or test expectations are weak or absent, report that gap explicitly
  instead of pretending those checks are already enforced.

### Tooling Gap Warning Policy

- If repository Go tooling for linting, vulnerability scanning, or testing is
  missing, weakly configured, or clearly not wired into normal workflows, warn
  the user explicitly.
- Recommend concrete additions when relevant: golangci-lint for lint
  aggregation, `govulncheck` for known-vulnerability scanning, race-enabled
  test runs in CI, and pre-commit or CI wiring for automatic enforcement.
- Treat missing quality gates as a reported risk, not as silent permission to
  skip validation.

## Toolchain Strategy (Primary + Fallback)

- Treat repository-configured tooling as the source of truth. If golangci-lint,
  staticcheck, or CI checks are configured, generate code that satisfies their
  active rules instead of relying on generic defaults.
- Primary stack: `go` toolchain (`build`, `vet`, `test`), `gofmt`,
  `golangci-lint`, `govulncheck`.
- Fallback stack when constraints require it:
  - lint: `staticcheck` standalone when golangci-lint is not adopted
  - formatting: `gofumpt` when the repo opts into stricter formatting
  - test running: plain `go test ./...` with `-race` and `-count=1` as needed
- Keep one-command check workflows discoverable in project docs/automation
  when possible.

## Config Resolution And Scaffolding

Treat real tool config as the source of truth:

1. inspect `.golangci.yml`, `.golangci.yaml`, `.golangci.toml`, or
   `.golangci.json` in the repo root first when they exist
2. inspect task-runner, CI, and Makefile entrypoints before assuming a command
   shape
3. use the bundled golangci-lint scaffold only when config is absent and the
   adopting repo wants this house style
4. treat the scaffold as a starter that still needs local adaptation for the
   module's Go version, enabled linters, and exclusion paths
5. do not silently install dependencies or mutate CI as part of scaffolding

## Tradeoff Handling

- Use the shared `ub-quality` decision-analysis baseline for major design or
  tooling choices.
- When Go-specific tradeoffs matter, call out compatibility, concurrency
  safety, delivery, and modernization cost explicitly in the option pros/cons.
- Default to the safest modern option unless compatibility, policy, or
  delivery constraints justify an alternative.
- Document any intentionally deferred cleanup or technical debt retained for
  compatibility.

## Legacy-Avoidance Guardrails

- Do not use `interface{}` in new code when `any` is available.
- Do not use deprecated `io/ioutil` functions in new code; use the `io` and
  `os` equivalents.
- Do not use deprecated global random seeding patterns in new code; prefer the
  current standard library random APIs.
- Do not add loop-variable copy workarounds when the module's Go version
  already scopes loop variables per iteration.
- Do not import experimental package variants when the standard library
  provides the same API at the module's floor.
- Do not use dot imports outside of narrowly scoped test helpers.
- Do not add new `GOPATH`-dependent layouts or tooling assumptions; module
  mode is the baseline.
- Do not swallow errors with `_` when the error is meaningful to the caller.

Migration-aware exception policy:

- Allow temporary legacy retention only for explicit compatibility constraints
  in existing code.
- Document exactly what is retained, why it is retained, and the next
  modernization step.

## Output Requirements

Treat this section as the stable output expectation for non-trivial Go work in
this catalog.

When generating or reviewing Go code, include:

1. Environment note: detected module layout, Go version contract, and
   relevant tooling context.
2. Source truth note: repo version/tooling reality and any material gap versus
   latest stable guidance.
3. Decision note: chosen approach and at least one alternative.
4. Tradeoff note: concise pros/cons for chosen and rejected paths.
5. Legacy note: removed legacy patterns or bounded exceptions with rationale.
6. Validation note: checks run (format/vet/lint/test) and outcomes.
7. Tooling gap note: missing or weak lint/vulnerability/test enforcement that
   the user should consider adding or wiring in.
8. Conflict note when relevant: `OFFICIAL_CONFLICT` or `UNVERIFIED` with a
   concise explanation and the implementation consequence.

When this skill is used to scaffold golangci-lint into another repository,
also include:

1. which files were created or skipped
2. which repo-local lint settings still need adaptation
3. the exact lint command the target repo should run next

## References

- Core rules and source-backed policy: `references/go-standards.md`
- Repository-specific workflow and validation baseline:
  `references/repository-go-workflows.md`
- Lint config discovery and starter behavior:
  `references/golangci-config-resolution.md`

## Completion Checklist

- Latest stable Go baseline is enforced intentionally against the module's
  declared version contract.
- Interfaces stay small and consumer-defined; generics are used only where
  they remove real duplication.
- Errors are wrapped, inspectable, and part of the documented contract.
- Concurrency has explicit ownership, cancellation, and leak-free lifetimes.
- Repository-configured format/vet/lint/test checks were run after edits, or
  an explicit reason was reported.
- No new legacy output is introduced.
- Missing lint/vulnerability/test enforcement was reported when relevant.
- Any retained legacy behavior is documented with a migration path.
- Any material official-source conflict or unverified non-trivial guidance is
  disclosed explicitly when relevant.
- Any scaffolded golangci-lint starter was reported as a starter profile
  rather than silent repo policy.
