# UB Go

Source: `.agents/skills/ub-go/SKILL.md`

`ub-go` guides Go implementation, tests, module hygiene, concurrency, and
repository logic. It favors modern Go patterns while still implementing
against the target module's real declared Go version and tooling. It treats
repository truth as the shipping boundary for every recommendation.

## Core Principles

- Detect repository Go truth first: `go.mod` language version, workspaces,
  build tags, and wired validation gates before choosing commands or syntax.
- Write modern Go against the module floor: current syntax where allowed and
  no unreleased features presented as shippable.
- Keep interfaces small and consumer-defined; accept interfaces, return
  concrete types; use generics only where they remove real duplication.
- Wrap errors with context and keep them inspectable; sentinel or typed
  errors are deliberate API contract decisions, never accidents.
- Make concurrency structured: context-first cancellation, owned goroutine
  lifetimes, and race-detector runs when concurrency is touched.
- Prefer modern standard library capabilities over third-party or
  experimental equivalents the module floor already covers.
- Test behavior with table-driven subtests and hermetic helpers; report
  missing race or fuzz coverage as explicit risk.
- Modernize incrementally instead of adding compatibility layers or
  retaining legacy Go patterns by habit.

## Behavior In Practice

- Starts by reading `go.mod`, `go.work`, CI, Makefiles or task wrappers, and
  lint configs before saying which Go command or syntax is safe.
- Compares repo truth with official Go documentation and release notes. If
  they disagree materially, it implements the repo-safe path and reports the
  migration path instead of pretending there is no conflict.
- Designs APIs around Go idioms: useful zero values, small consumer-side
  interfaces, `any` instead of `interface{}`, and standard library generic
  helpers where the module floor provides them.
- Treats error flow as part of the API: `%w` wrapping, `errors.Is`/`As`
  inspection, joined errors where multiple failures matter, and early
  returns that keep the happy path flat.
- Makes goroutine ownership explicit: context propagation, structured groups
  over hand-managed wait groups, and clear exit conditions so nothing leaks.
- Prefers structured logging with levels and key-value context in new code.
- Shapes tests as table-driven subtests with parallel-safe helpers, and adds
  fuzz targets for untrusted-input functions where the repo embraces fuzzing.
- Treats `gofmt`, `go vet`, golangci-lint, and `govulncheck` as detected repo
  truth. Missing lint, vulnerability, or test wiring is reported as a tooling
  gap, not silently ignored.
- Avoids new legacy output: no fresh `interface{}`, deprecated `io/ioutil`
  helpers, deprecated random seeding, loop-variable copy workarounds on
  modern floors, or panic-driven control flow for expected errors.

## Reference Highlights

- `.agents/skills/ub-go/references/go-standards.md`: encodes the modern Go
  baseline: module-faithful builds, consumer-side interfaces, generics
  discipline, wrapped errors, structured concurrency, modern standard
  library preferences, testing practice, and legacy-avoidance rules with an
  official source map.
- `.agents/skills/ub-go/references/repository-go-workflows.md`: how to
  discover the target repository's actual Go workflow, module and version
  contract, active lint and test commands, build tags, and CI truth before
  presenting any command as required.
- `.agents/skills/ub-go/references/golangci-config-resolution.md`:
  golangci-lint config discovery order, config format awareness, what counts
  as real lint policy, when the bundled starter can be scaffolded, and which
  settings remain repo-local decisions.
- `.agents/skills/ub-go/assets/golangci-template/.golangci.yml`: starter
  golangci-lint profile used only when a repository explicitly wants the
  house baseline and lacks an active local config.

## Progressive Disclosure

The main skill sets the Go posture. Deeper references load when the task
needs specifics: Go standards for implementation, workflow discovery for repo
validation, and golangci-lint resolution plus the bundled scaffold helper
only when lint setup is actually in scope.

## Common Invocation Examples

- "Use `ub-go` to add tests for this handler."
- "Review this package for error wrapping and goroutine leaks."
- "Refactor this service without changing its public API."
- "Scaffold the golangci-lint baseline for a repo that has no lint config
  yet."

## Boundaries

Do not use it as a general documentation or workflow-planning skill. Pair it
with `ub-workflow` when the Go change itself needs planning artifacts.

## Tradeoffs

Strength: makes Go changes safer by aligning modern language practice with
the repository's actual validation surface and concurrency risks.

Cost: strict interface and error-contract work can reveal follow-up
modernization outside the initial task, especially in older or lint-free
projects.
