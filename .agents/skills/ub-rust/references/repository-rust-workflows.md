# Repository Rust Workflows

Use this reference to resolve a repository's actual Rust toolchain, workspace,
and validation truth before recommending commands or tooling.

It should help the agent inspect local reality, not hardcode one repository's
workflow into a distributable skill.

## Toolchain and Workspace Baseline

Inspect the target repository for:

1. `edition` and `rust-version` in `Cargo.toml`, plus `rust-toolchain.toml`
   channel pinning
2. workspace layout: single crate, virtual workspace, member globs, and
   workspace-inherited dependencies or lints
3. whether the repo is an application, a library, a CLI tool, an FFI crate,
   or a mixed workspace
4. the active lint policy: `[lints]`/`[workspace.lints]` tables,
   `clippy.toml`, `rustfmt.toml`, and CI lint flags
5. feature flags and cfg matrices that change what compiles
6. `build.rs` scripts, code generation, and vendored or patched dependencies
7. `.cargo/config.toml` for aliases, target settings, and registry
   configuration

## Enforced Validation Baseline

Treat the repository's wired checks as the real baseline.
Inspect task runners, Makefiles, CI, and pre-commit hooks for the actual
Rust-oriented gates.

Common examples:

1. `cargo fmt --check`
2. `cargo clippy` with explicit deny/warn levels
3. targeted or full `cargo test` commands, including doc tests
4. `cargo deny check` or `cargo audit` supply-chain runs
5. build matrix checks across targets, features, or toolchain versions
6. MSRV verification jobs

## Not Yet Repository-Wired

Recommend extra tools only as explicit gaps when they are not already wired
into the repository.

Typical examples:

1. clippy in CI
2. an explicit `[lints]` policy
3. cargo-deny or cargo-audit
4. Miri for unsafe-heavy crates

When advising users inside any repository:

1. treat the detected edition and `rust-version` as the shipping constraint
   even when official docs describe newer features
2. recommend missing tools as improvements, not as if they were already part
   of the enforced baseline
3. keep guidance consistent with the repo's actual workload instead of
   assuming a service-backend shape
4. do not recommend syntax or standard library APIs above the crate's floor
   as if they were currently shippable

## Practical Command Patterns

Use the command shape that matches the target repository's tooling.

Recommended resolution order:

1. a repo wrapper such as `task`, `make`, `just`, or a documented cargo alias
2. direct cargo commands scoped to touched crates first
   (`cargo check -p <crate>`, `cargo test -p <crate>`)
3. lint and audit commands (`cargo clippy`, `cargo deny check`) only after
   confirming they are installed or wired locally

Scoping guidance:

1. prefer `cargo check` for fast iteration before full builds
2. run doc tests when public API docs changed
3. run the full workspace only when failures indicate cross-crate impact
4. respect feature matrices: test with the feature set CI actually uses

## Starter Lint Policy

This skill ships a reusable lint-table starter:

1. `assets/lints-template/Cargo-lints.toml`

It is merge material for `Cargo.toml`, applied as a reviewed edit. Use it only
when a target repository wants this lint baseline and has no explicit lint
policy yet. See `references/cargo-lints-resolution.md` for adoption steps.

## Packaging and Release Guidance

Because adopting repositories range from libraries to services to CLI tools:

1. keep binary crates thin; put logic in library crates so it stays testable
2. use workspace dependency inheritance to keep versions consistent
3. for published crates, keep `rust-version` accurate and document the MSRV
   policy
4. align generated Rust with the active lint policy, including clippy levels
   and rustfmt configuration
