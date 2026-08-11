# UB Rust

Source: `.agents/skills/ub-rust/SKILL.md`

`ub-rust` guides Rust implementation, tests, workspace hygiene, lint policy,
and repository logic. It favors modern Rust patterns while still implementing
against the target crate's real edition, toolchain floor, and tooling. It
treats repository truth as the shipping boundary for every recommendation.

## Core Principles

- Detect repository Rust truth first: edition, minimum supported Rust
  version, workspace layout, and wired validation gates before choosing
  commands or syntax.
- Write modern Rust against the crate floor: current stable patterns where
  allowed and no nightly-only features presented as shippable.
- Design ownership-first APIs: borrow over clone, typed domain values over
  bare primitives, and invalid states made unrepresentable where it pays
  off.
- Keep errors structured and source-chained; production paths never rely on
  `unwrap()`, and justified `expect` messages document real invariants.
- Match the repo's async runtime truth; keep blocking work out of async
  contexts and make `Send`/`Sync` expectations explicit at boundaries.
- Keep `unsafe` minimal, encapsulated, and justified with safety comments.
- Treat lint policy as configuration, not prose: manifest lint tables,
  clippy settings, and CI flags are the enforcement source of truth.
- Modernize incrementally instead of adding compatibility layers or
  retaining legacy Rust patterns by habit.

## Behavior In Practice

- Starts by reading `Cargo.toml`, `rust-toolchain.toml`, workspace members,
  `.cargo/config.toml`, CI, and lint configs before saying which cargo
  command or syntax is safe.
- Compares repo truth with official Rust documentation and release notes. If
  they disagree materially, it implements the repo-safe path and reports the
  migration path instead of pretending there is no conflict.
- Designs APIs around ownership: borrowed views at boundaries, owned returns
  where callers need them, newtypes for identifiers, builders for complex
  construction, and conversion traits over ad hoc methods.
- Treats error flow as part of the API: structured error types with source
  chains in libraries, dynamic top-level errors only at application edges,
  and `?` propagation that keeps the happy path readable.
- Models state with exhaustive enums and avoids catch-all match arms that
  would silently absorb future variants in domain logic.
- Respects the existing async runtime instead of introducing a second one,
  and isolates runtime-specific spawning at the edges.
- Reviews `unsafe` blocks against documented invariants and recommends
  deeper checking when nontrivial unsafe code is touched.
- Treats rustfmt, clippy, manifest lint tables, and supply-chain audit tools
  as detected repo truth. Missing lint, audit, or test wiring is reported as
  a tooling gap, not silently ignored.
- Avoids new legacy output: no pre-2018 idioms, no deprecated
  uninitialized-memory APIs, no lazy-static-style dependencies where the
  standard library covers the need, and no blanket lint allows without
  documented reasons.

## Reference Highlights

- `.agents/skills/ub-rust/references/rust-standards.md`: encodes the modern
  Rust baseline: edition-aware implementation, ownership-first API design,
  structured errors, async and concurrency discipline, unsafe policy,
  testing practice, and legacy-avoidance rules with an official source map.
- `.agents/skills/ub-rust/references/repository-rust-workflows.md`: how to
  discover the target repository's actual Rust workflow, toolchain and
  edition contract, feature matrices, active lint and test commands, and CI
  truth before presenting any command as required.
- `.agents/skills/ub-rust/references/cargo-lints-resolution.md`: lint policy
  discovery across manifest lint tables, clippy and rustfmt configs, and CI
  flags, plus when and how the bundled lint-table starter is adopted as a
  reviewed edit.
- `.agents/skills/ub-rust/assets/lints-template/Cargo-lints.toml`: starter
  lint profile used only when a repository explicitly wants the house
  baseline and has no explicit lint policy yet; always applied as a reviewed
  `Cargo.toml` edit, never a scripted mutation.

## Progressive Disclosure

The main skill sets the Rust posture. Deeper references load when the task
needs specifics: Rust standards for implementation, workflow discovery for
repo validation, and lint-policy resolution plus the bundled starter only
when lint setup is actually in scope.

## Common Invocation Examples

- "Use `ub-rust` to add tests for this parser."
- "Review this crate for error handling and unnecessary clones."
- "Refactor this module without breaking the public API."
- "Help this workspace adopt an explicit lint policy."

## Boundaries

Do not use it as a general documentation or workflow-planning skill. Pair it
with `ub-workflow` when the Rust change itself needs planning artifacts.

## Tradeoffs

Strength: makes Rust changes safer by aligning modern language practice with
the repository's actual validation surface, ownership model, and unsafe
boundaries.

Cost: strict ownership and error-contract work can reveal follow-up
modernization outside the initial task, especially in older or lint-free
projects.
