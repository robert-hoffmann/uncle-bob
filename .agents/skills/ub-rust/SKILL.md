---
name: ub-rust
description: Use this skill for Rust code, crates, tests, and tooling. Apply it when the task involves Rust files, Cargo.toml or workspaces, ownership or lifetimes, traits and generics, error handling, async code, clippy or rustfmt, unsafe review, or Rust application and repository logic.
---

# UB Rust

## Overview

Use this skill to enforce latest stable Rust modern defaults: edition-aware
implementation, ownership-first API design, structured error handling,
lint-policy discipline, and repository-truth validation.

Generate modern patterns for new code and refactor legacy patterns
incrementally when touching existing code.

Write against the crate's declared edition and minimum supported Rust version,
but structure code so it can move cleanly toward newer stable releases instead
of accumulating compatibility layers.

## When Not To Use

- Do not use this skill for workflow intake, sprint planning, or resumable
  initiative orchestration; defer that to `ub-workflow`.
- Do not use this skill as the primary surface when the main problem is owned
  by a non-Rust workflow, documentation, or framework skill.
- Do not use this skill as a generic documentation-normalization layer when
  the main task is Markdown structure or documentation quality rather than
  Rust implementation.

## Bundled Assets

This skill ships a reusable Cargo lint-table starter under `assets/`.

It is merge material for `Cargo.toml`, not a standalone config file: the merge
target always already exists, so adoption stays a deliberate, reviewed edit
instead of a scripted mutation. See
`references/cargo-lints-resolution.md` for when and how to apply it.

## Load References On Demand

- Read `../ub-authoring/references/authoring-conventions.md` when adjusting
  shared routing guidance, output structure, or cross-skill authoring
  conventions.
- Load and apply `references/rust-standards.md` for canonical Rust rules and
  toolchain policy.
- Load and apply `references/repository-rust-workflows.md` for resolving the
  target repository's actual Rust validation and build-tooling baseline.
- Load `references/cargo-lints-resolution.md` when lint config discovery,
  `[lints]` table adoption, or the bundled starter matters.

## Skill Coordination

- Co-load this skill with `ub-quality` for cross-language structure,
  readability, and decision-analysis baselines.
- Defer planning artifacts and resumable delivery to `ub-workflow` when the
  Rust change itself needs them.

## Forward-Compatibility Contract

- Implement for the crate's actual declared edition, minimum supported Rust
  version, and dependency floor.
- Bias design toward the next stable upgrade path rather than preserving
  older-edition behavior by default.
- Do not emit syntax or standard library APIs that the crate's declared floor
  cannot compile.
- Add feature-gated fallbacks or compatibility shims only when an explicit
  support contract or staged migration plan requires them.

## Core Workflow

1. Detect runtime and tooling truth from project files (`Cargo.toml`,
   `Cargo.lock`, `rust-toolchain.toml`, `.cargo/config.toml`, CI, existing
   lint configs).
2. Confirm the edition and minimum-supported-Rust-version contract before
   proposing implementation.
3. Compare official guidance, repo truth, and observed code reality for
   non-trivial or version-sensitive recommendations.
4. Surface `OFFICIAL_CONFLICT` when authoritative sources, repo truth, or
   live code reality materially disagree on a non-trivial recommendation.
5. Surface `UNVERIFIED` when a non-trivial claim could not be confirmed in
   official sources after targeted research.
6. Propose at least two viable implementation paths for non-trivial Rust
   work, with concise pros/cons.
7. Choose the simplest path that satisfies correctness, maintainability, and
   project constraints.
8. Write or adjust tests first for behavior changes.
9. Implement minimal changes to pass tests, then refactor while preserving
   behavior and boundaries.
10. Run repository-configured validation after modifying Rust code, starting
    with the smallest relevant scope.
11. Report outcomes, bounded exceptions, any conflict or uncertainty
    disclosures, and missing tooling gaps that materially reduce confidence.
12. If a repository wants this lint baseline but has no explicit lint policy
    yet, walk the user through adopting the bundled lint-table starter as a
    reviewed `Cargo.toml` edit and explain the required repo-local
    adaptations.

## Version & Research Policy

- Target the latest stable release of Rust for guidance, but implement
  against the crate's actual declared edition and version contract.
- Detect the project's actual Rust floor from `Cargo.toml` (`edition`,
  `rust-version`), `rust-toolchain.toml`, lockfiles, and CI configuration.
- Use web search to verify current best practices, API availability, and
  migration guidance against official Rust documentation and release notes.
- Treat repo truth as the gold implementation standard when deciding what can
  actually ship without breaking the current project.
- Treat official Rust docs as the preferred guidance baseline for
  forward-looking design and migration-ready patterns.
- If official guidance and repo truth diverge materially on a non-trivial
  recommendation, surface `OFFICIAL_CONFLICT`, implement the repo-safe path,
  and explain the forward migration path.
- If a non-trivial claim cannot be confirmed in official sources after
  targeted research, mark it `UNVERIFIED` or avoid presenting it as settled
  guidance.
- Keep conflict and uncertainty disclosure scoped to non-trivial,
  version-sensitive, or contested guidance rather than trivial edits.
- Do not generate syntax or standard library behavior only available on
  nightly or in unreleased Rust versions unless the user explicitly requests
  it.
- When the crate's declared floor is behind latest stable, note the version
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
- Trigger signals: Rust release and edition changes, standard library
  additions that replace common third-party crates, clippy lint set changes,
  or repository validation changes that alter the real enforced baseline.
- Enforcement: advisory only; freshness should highlight review targets
  without pretending missing lint or test wiring is automatically a blocker
  in every adopting repository.
- Stable core: ownership-first APIs, structured errors, explicit lint policy,
  bounded unsafe, and repository-truth validation remain the durable baseline
  even when tooling preferences evolve.

## Implementation Rules

### Editions, Toolchain, and Workspace

- Treat `Cargo.toml` as the source of truth for edition, minimum supported
  Rust version, features, and dependency floor.
- Respect `rust-toolchain.toml` pinning when present; do not assume a newer
  toolchain than the repo declares.
- In workspaces, prefer workspace-inherited dependencies and lint tables over
  per-crate duplication.
- Use the official edition migration tooling for edition moves instead of
  hand-editing syntax across the tree.

### Ownership and API Design

- Prefer borrowing over cloning; treat `.clone()` calls added purely to
  satisfy the borrow checker as design signals to revisit.
- Accept borrowed views (`&str`, `&[T]`, `impl AsRef<...>`) at API
  boundaries when practical; return owned types when the caller needs
  ownership.
- Use newtypes for domain identifiers and units instead of bare primitives.
- Use builder or typed-constructor patterns for complex construction; make
  invalid states unrepresentable with enums and typestates where it pays off.
- Mark value-returning functions and important results `#[must_use]` when
  ignoring them is a likely bug.
- Use `#[non_exhaustive]` on public enums and structs that will grow.
- Implement `From`/`TryFrom` for conversions instead of ad hoc methods.

### Error Handling

- Return `Result` and propagate with `?`; keep the happy path readable.
- Libraries: define structured error types (enum-per-module or dedicated
  error crates) that implement `std::error::Error` with proper `source`
  chains.
- Applications: a dynamic top-level error type is acceptable at the outermost
  layers; keep typed errors where callers branch on failure kinds.
- Do not `unwrap()`/`expect()` on production paths; when an invariant truly
  cannot fail, use `expect("why this cannot fail")` with the reason, and
  allow relaxed policy inside tests.
- Never panic across an FFI boundary.

### Enum Modeling and Exhaustiveness

- Model state with enums and match exhaustively; avoid catch-all `_` arms
  that would silently absorb future variants in domain logic.
- Use `let`-`else` for early returns on refutable patterns.

### Concurrency and Async

- Pick the async runtime from repo truth; do not introduce a second runtime
  into a project that already has one.
- Keep async functions runtime-agnostic where practical; isolate
  runtime-specific spawning at the edges.
- Never block inside async contexts; move blocking work to the runtime's
  blocking facility or a dedicated thread.
- Make `Send`/`Sync` expectations explicit at public async boundaries and
  document cancellation behavior for long-running tasks.
- Prefer scoped threads and message passing when they are simpler than shared
  mutable state; keep lock scopes minimal.

### Unsafe Policy

- Keep `unsafe` minimal, encapsulated behind safe APIs, and justified with a
  `// SAFETY:` comment stating the upheld invariants.
- Do not add new `unsafe` for performance without measurement.
- Recommend Miri or equivalent checking when touching nontrivial unsafe
  code.

### Lint and Format Policy

- `cargo fmt` with the repo's rustfmt configuration is non-negotiable.
- Treat the repository's lint policy (`[lints]`/`[workspace.lints]` tables,
  `clippy.toml`, CI flags) as the enforcement source of truth.
- Prefer lint-expectation attributes over blanket allows so suppressions
  stay justified and self-cleaning where the toolchain supports them; always
  scope suppressions narrowly with a reason.

### Testing

- Unit tests live in-module under `#[cfg(test)]`; integration tests live in
  `tests/`; public API examples become doc tests.
- Test behavior, not implementation details; use property-based testing for
  parser-like and invariant-heavy code when the repo embraces it.
- Keep tests hermetic; put external systems behind traits and use small
  hand-written fakes before reaching for mock frameworks.

### Post-Edit Validation Contract

- After generating or modifying Rust code, run the repository-configured
  checks that are relevant to the touched scope.
- Minimum expectation: `cargo fmt --check` (or the repo formatter command),
  `cargo clippy` when clippy is part of the repo baseline, and targeted
  `cargo test` coverage when tests exist or behavior changed.
- Start narrow (`cargo check -p <crate>`, targeted tests) and widen only when
  failures indicate broader impact.
- Fix newly introduced lint/build/test failures before finalizing when they
  are within the task scope.
- If a configured check cannot be run, state exactly why it was skipped or
  blocked.

Repository truth note:

- Detect the host repository's actual format, lint, and test baseline before
  presenting a command or gate as established truth.
- clippy, cargo-deny, and cargo-audit are often strong recommendations for
  Rust-heavy repos, but present them as active gates only when the host
  repository has actually wired them.
- If lint or test expectations are weak or absent, report that gap explicitly
  instead of pretending those checks are already enforced.

### Tooling Gap Warning Policy

- If repository Rust tooling for linting, supply-chain auditing, or testing
  is missing, weakly configured, or clearly not wired into normal workflows,
  warn the user explicitly.
- Recommend concrete additions when relevant: clippy in CI, an explicit
  `[lints]` policy, cargo-deny or cargo-audit for supply-chain checks, and
  doc tests for public APIs.
- Treat missing quality gates as a reported risk, not as silent permission to
  skip validation.

## Toolchain Strategy (Primary + Fallback)

- Treat repository-configured tooling as the source of truth. If clippy,
  rustfmt, or CI checks are configured, generate code that satisfies their
  active rules instead of relying on generic defaults.
- Primary stack: `cargo` (`check`, `build`, `test`, `doc`), `rustfmt`,
  `clippy`.
- Recommended additions when relevant: cargo-deny or cargo-audit for
  supply-chain checks, Miri for unsafe-heavy crates, a faster test runner
  only when the repo has already adopted one.
- Keep one-command check workflows discoverable in project docs/automation
  when possible.

## Config Resolution And Scaffolding

Treat real tool config as the source of truth:

1. inspect `[lints]`/`[workspace.lints]` in `Cargo.toml`, `clippy.toml`,
   `rustfmt.toml`, and CI lint flags first when they exist
2. inspect task-runner, CI, and `.cargo/config.toml` entrypoints before
   assuming a command shape
3. offer the bundled lint-table starter only when no explicit lint policy
   exists and the adopting repo wants this house style
4. apply the starter as a reviewed `Cargo.toml` edit, adapted to workspace
   layout and the crate's supported toolchain floor
5. do not silently install tools, mutate CI, or rewrite `Cargo.toml` as part
   of adoption

## Tradeoff Handling

- Use the shared `ub-quality` decision-analysis baseline for major design or
  tooling choices.
- When Rust-specific tradeoffs matter, call out compile-time cost, API
  stability, unsafe surface, and modernization cost explicitly in the option
  pros/cons.
- Default to the safest modern option unless compatibility, policy, or
  delivery constraints justify an alternative.
- Document any intentionally deferred cleanup or technical debt retained for
  compatibility.

## Legacy-Avoidance Guardrails

- Do not generate pre-2018-edition idioms (`extern crate`, path-based module
  declarations) in new code.
- Do not use `#[macro_use]` where explicit `use` imports work.
- Do not use deprecated uninitialized-memory APIs; use `MaybeUninit`.
- Do not add lazy-static-style dependencies when the standard library's
  once-initialization types cover the need at the crate's floor.
- Do not use deprecated error-handling crates or the legacy `try!` macro.
- Do not add blanket `#[allow(...)]` at crate or module level to silence
  lints without a documented reason.
- Do not introduce new nightly-only features into stable-channel crates.

Migration-aware exception policy:

- Allow temporary legacy retention only for explicit compatibility
  constraints in existing code.
- Document exactly what is retained, why it is retained, and the next
  modernization step.

## Output Requirements

Treat this section as the stable output expectation for non-trivial Rust work
in this catalog.

When generating or reviewing Rust code, include:

1. Environment note: detected edition, toolchain floor, workspace layout, and
   relevant tooling context.
2. Source truth note: repo version/tooling reality and any material gap
   versus latest stable guidance.
3. Decision note: chosen approach and at least one alternative.
4. Tradeoff note: concise pros/cons for chosen and rejected paths.
5. Legacy note: removed legacy patterns or bounded exceptions with rationale.
6. Validation note: checks run (format/clippy/test/doc) and outcomes.
7. Tooling gap note: missing or weak lint/audit/test enforcement that the
   user should consider adding or wiring in.
8. Conflict note when relevant: `OFFICIAL_CONFLICT` or `UNVERIFIED` with a
   concise explanation and the implementation consequence.

When this skill is used to adopt the lint-table starter in another
repository, also include:

1. which `Cargo.toml` sections were proposed or edited and why
2. which repo-local lint levels still need adaptation
3. the exact lint command the target repo should run next

## References

- Core rules and source-backed policy: `references/rust-standards.md`
- Repository-specific workflow and validation baseline:
  `references/repository-rust-workflows.md`
- Lint policy discovery and starter adoption:
  `references/cargo-lints-resolution.md`

## Completion Checklist

- Latest stable Rust baseline is enforced intentionally against the crate's
  declared edition and version contract.
- APIs prefer borrowing, typed domain values, and unrepresentable invalid
  states where practical.
- Errors are structured, source-chained, and free of production-path
  `unwrap()`.
- Async and concurrency choices match the repo's runtime truth with explicit
  boundaries.
- Unsafe code is minimal, encapsulated, and justified with safety comments.
- Repository-configured format/clippy/test checks were run after edits, or an
  explicit reason was reported.
- No new legacy output is introduced.
- Missing lint/audit/test enforcement was reported when relevant.
- Any retained legacy behavior is documented with a migration path.
- Any material official-source conflict or unverified non-trivial guidance is
  disclosed explicitly when relevant.
- Any adopted lint-table starter was reported as a starter profile rather
  than silent repo policy.
