# Rust Standards (Portable, Non-Formatting, Latest Stable)

> Verify these standards against the latest official Rust documentation and
> release notes via web search.

This reference codifies Rust standards for the target repository or project
after local toolchain and workspace truth has been inspected.
It is aligned to official Rust and tooling guidance without assuming one
specific host repository.

## 1. Platform and Environment

- Runtime baseline: latest stable Rust (detect from `Cargo.toml`,
  `rust-toolchain.toml`, and CI, and verify via web search).
- Prefer the newest stable edition for new crates; migrate existing crates
  with the official edition tooling (`cargo fix --edition`) rather than
  hand-editing syntax.
- Declare `rust-version` (MSRV) in `Cargo.toml` and keep it accurate; modern
  cargo resolvers are MSRV-aware and use it to pick compatible dependency
  versions.
- Respect `rust-toolchain.toml` pinning; do not assume a newer toolchain than
  the repo declares.

## 2. Implementation Strategy

- Let the type system carry invariants: prefer designs where invalid states
  do not compile over designs that validate at runtime.
- Prefer clear, boring Rust over clever type-level abstractions; readability
  is a hard constraint.
- Implement against the crate's declared edition and MSRV, but bias design
  toward the next stable upgrade path instead of preserving older-edition
  behavior by default.
- Use iterators and combinators where they read clearly; drop to explicit
  loops when the combinator chain stops being obvious.
- For non-trivial work, explicitly compare at least two approaches with
  pros/cons.

## 2A. Source Truth And Disclosure

- Treat target-project truth as the shipping constraint: detect the active
  edition, MSRV, features, and tooling before recommending implementation
  details.
- Treat official Rust docs, release notes, and the Cargo book as the
  preferred guidance baseline for forward-looking design and migration-ready
  patterns.
- If official docs, target-project truth, or live code reality materially
  disagree on a non-trivial recommendation, surface `OFFICIAL_CONFLICT`,
  implement the project-safe path, and explain the forward migration path.
- If a non-trivial claim cannot be confirmed in official sources after
  targeted research, mark it `UNVERIFIED` or avoid presenting it as settled
  guidance.
- Keep these disclosures scoped to non-trivial, version-sensitive, or
  contested guidance rather than every trivial edit.
- Do not teach nightly-only features (for example type-alias-impl-trait or
  unstable cargo capabilities) as current practice; name the stable
  alternative instead.

## 3. Ownership and API Design

- Prefer borrowing over cloning; treat `.clone()` added purely to satisfy the
  borrow checker as a design signal to revisit.
- Accept borrowed views (`&str`, `&[T]`, `impl AsRef<...>`) at API
  boundaries when practical; return owned types when the caller needs
  ownership.
- Use newtypes for domain identifiers and units instead of bare primitives.
- Use builders or typed constructors for complex construction; use typestate
  patterns where the extra machinery genuinely prevents misuse.
- Mark value-returning functions and important results `#[must_use]` when
  ignoring them is a likely bug.
- Use `#[non_exhaustive]` on public enums and structs that will grow.
- Implement `From`/`TryFrom` for conversions instead of ad hoc methods.
- Follow the official API guidelines for naming, trait implementations
  (`Debug`, `Clone`, `Default`, `PartialEq` where sensible), and
  documentation of public items.

## 4. Error Handling

Choose the error model explicitly by layer:

- Libraries: structured error types implementing `std::error::Error` with
  proper `source` chains; derive-based error crates in the thiserror style
  are the community default.
- Applications: a dynamic top-level error type in the anyhow style is
  acceptable at the outermost layers; keep typed errors where callers branch
  on failure kinds.

Rules:

- Return `Result` and propagate with `?`; keep the happy path readable.
- No `unwrap()`/`expect()` on production paths; when an invariant truly
  cannot fail, use `expect("why this cannot fail")` with the reason, and
  allow relaxed policy inside tests.
- Never panic across an FFI boundary.
- Use `let`-`else` for early returns on refutable patterns, and let chains
  (including if-let match guards on floors that support them) instead of
  nested conditionals.

## 5. Modern Language and Standard Library Preferences

- `std::sync::OnceLock` and `LazyLock` for lazy statics instead of
  lazy_static or once_cell dependencies when the crate floor provides them.
- Native `async fn` in traits where object safety allows; know the
  `Send`-bound caveats for generic executors, and use async closures on
  floors that support them.
- `cfg_select!` for compile-time configuration selection instead of the
  cfg-if crate on floors that provide it.
- `assert_matches!`/`debug_assert_matches!` for pattern assertions in tests
  on floors that provide them.
- `matches!`, exhaustive `match`, and enum-driven state instead of boolean
  flag clusters.
- Const generics and const fn where they move checks to compile time without
  obscuring the API.
- Standard atomic and cell update helpers over hand-rolled read-modify-write
  loops where the floor provides them.

Notes:

- Check the crate's MSRV before using newer standard library APIs; recommend
  the upgrade rather than silently emitting incompatible code.
- Edition changes alter defaults (resolver behavior, lifetime capture,
  unsafe requirements on extern blocks); read the edition guide when moving
  editions instead of assuming old defaults.

## 6. Concurrency and Async

- Pick the async runtime from repo truth; tokio is the common default, but
  never introduce a second runtime into a project that already has one.
- Keep async functions runtime-agnostic where practical; isolate
  runtime-specific spawning at the edges.
- Never block inside async contexts; move blocking work to the runtime's
  blocking facility or a dedicated thread.
- Make `Send`/`Sync` expectations explicit at public async boundaries and
  document cancellation behavior for long-running tasks.
- Prefer scoped threads (`std::thread::scope`) and message passing when they
  are simpler than shared mutable state; keep lock scopes minimal and never
  hold a lock across an `.await`.

## 7. Unsafe Policy

- Keep `unsafe` minimal and encapsulated behind safe APIs.
- Every `unsafe` block carries a `// SAFETY:` comment stating the invariants
  it relies on and why they hold.
- Use `MaybeUninit` for uninitialized memory; deprecated uninitialized-memory
  APIs are forbidden.
- Do not add new `unsafe` for performance without measurement.
- Recommend Miri runs for crates with nontrivial unsafe code.
- Remember modern editions require `unsafe` on extern blocks; treat FFI
  declarations as reviewed, unsafe surface.

## 8. Lint, Format, and Toolchain Policy

### Baseline

- `cargo fmt` with the repo's rustfmt configuration is non-negotiable.
- clippy is the standard lint layer; express repo policy in
  `[lints]`/`[workspace.lints]` manifest tables when the toolchain floor
  supports them, with `clippy.toml` for lint-specific settings.
- Prefer `#[expect(lint, reason = "...")]` over `#[allow]` where the floor
  supports it, so suppressions fail when they stop being needed; always
  scope suppressions narrowly.
- Restriction lints such as `clippy::unwrap_used` enforce production-path
  discipline; relax them in tests with scoped, justified attributes.

### Tooling Stance (Primary + Fallback)

Primary stack:

- Build/test: `cargo check`, `cargo build`, `cargo test` (including doc
  tests)
- Format: `cargo fmt`
- Lint: `cargo clippy`

Recommended additions when relevant:

- cargo-deny or cargo-audit for supply-chain and advisory checks
- Miri for unsafe-heavy crates
- a faster test runner (for example cargo-nextest) only when the repo has
  already adopted one

Operational guidance:

- Treat actual manifest lint tables, `clippy.toml`, `rustfmt.toml`, and CI
  flags as the policy source of truth when they exist; use the bundled
  starter only when a repo wants this house style and has no explicit
  policy.
- After generating or modifying Rust code, run the configured checks that
  apply to the touched scope instead of assuming code generation is
  sufficient.
- Start with touched crates (`cargo check -p`, targeted tests), then widen
  only when failures indicate broader impact.
- If configured tooling cannot be run, report the exact blocker.
- If linting, auditing, or testing is missing or not wired into routine
  workflows, warn the user and recommend concrete additions rather than
  silently accepting the gap.

## 9. Dependencies and Workspace Hygiene

- Prefer the standard library first; add dependencies only when they provide
  clear correctness, maintainability, or DX value.
- Use `cargo add` and workspace dependency inheritance
  (`[workspace.dependencies]`) to keep versions consistent across member
  crates.
- Keep feature flags additive and documented; test the feature combinations
  CI actually builds.
- Review transitive dependency growth; supply-chain checks (cargo-deny,
  cargo-audit) are strong recommendations for released crates and services.
- Keep `Cargo.lock` committed for applications; follow current official
  guidance and repo policy for libraries.

## 10. Architecture and Boundaries

- Preserve layered flow: transport -> service -> repository -> data.
- Keep domain language consistent between implementation and tests.
- Avoid leaking storage or transport details into domain logic.
- Keep binary crates thin; put logic in library crates so it stays testable.
- Use visibility deliberately: `pub(crate)` and module boundaries are API
  design tools, not afterthoughts.

## 11. Testing Practice

- Unit tests live in-module under `#[cfg(test)]`; integration tests live in
  `tests/`; public API examples become doc tests.
- Test behavior, not implementation details; use pattern assertions where
  they read better than equality on whole structs.
- Use property-based testing for parser-like and invariant-heavy code when
  the repo embraces it.
- Keep tests hermetic; put external systems behind traits and use small
  hand-written fakes before reaching for mock frameworks.
- Treat missing tests, missing doc tests on public APIs, or missing clippy
  wiring as explicit quality risks worth reporting.

## 12. Legacy Patterns to Avoid (Migration-Only Exceptions)

- Pre-2018-edition idioms in new code: `extern crate`, path-based module
  declarations, `#[macro_use]` where explicit `use` imports work.
- Deprecated uninitialized-memory APIs; use `MaybeUninit`.
- lazy_static or once_cell dependencies where the standard library's
  once-initialization types cover the need at the crate floor.
- Deprecated error-handling crates (failure, error-chain) and the legacy
  `try!` macro; use `?` with thiserror/anyhow-style errors.
- The cfg-if crate on floors where `cfg_select!` is available.
- Blanket `#[allow(...)]` at crate or module level without a documented
  reason; prefer lint expectations.
- Nightly-only features in stable-channel crates.

Exception policy:

- Temporary retention is allowed only for explicit compatibility constraints.
- Document what is retained, why it remains, and the follow-up modernization
  step.

## 13. Source Map (Official References)

- Rust release blog: <https://blog.rust-lang.org/>
- Edition guide: <https://doc.rust-lang.org/edition-guide/>
- The Rust Book: <https://doc.rust-lang.org/book/>
- Rust API Guidelines: <https://rust-lang.github.io/api-guidelines/>
- Standard library docs: <https://doc.rust-lang.org/std/>
- Cargo book, manifest and `rust-version`:
  <https://doc.rust-lang.org/cargo/reference/manifest.html>
- Cargo `[lints]` reference:
  <https://doc.rust-lang.org/cargo/reference/lints.html>
- Cargo workspaces and dependency inheritance:
  <https://doc.rust-lang.org/cargo/reference/workspaces.html>
- Clippy lint index: <https://doc.rust-lang.org/stable/clippy/lints.html>
- rustfmt: <https://github.com/rust-lang/rustfmt>
- Lint levels and `#[expect]`:
  <https://doc.rust-lang.org/rustc/lints/levels.html>
- Rustonomicon (unsafe): <https://doc.rust-lang.org/nomicon/>
- Miri: <https://github.com/rust-lang/miri>
- Async book: <https://rust-lang.github.io/async-book/>
- async fn in traits announcement:
  <https://blog.rust-lang.org/2023/12/21/async-fn-rpit-in-traits/>
- Tokio docs: <https://tokio.rs/>
- thiserror: <https://docs.rs/thiserror/>
- anyhow: <https://docs.rs/anyhow/>
- cargo-deny: <https://embarkstudios.github.io/cargo-deny/>
- cargo-audit: <https://docs.rs/cargo-audit/>
