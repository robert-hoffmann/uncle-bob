# Cargo Lint Policy Resolution

Use this reference when deciding what lint policy actually applies in a target
repository and whether the bundled lint-table starter should be adopted.

## Resolution Order

1. `[workspace.lints]` in the workspace root `Cargo.toml`, inherited by
   member crates that declare `[lints] workspace = true`, is the broadest
   policy surface.
2. A per-crate `[lints]` table overrides nothing silently: a crate either
   inherits the workspace table or defines its own.
3. `clippy.toml` configures individual clippy lint behavior (thresholds,
   allowed names) but does not set lint levels.
4. `rustfmt.toml` (or `.rustfmt.toml`) owns formatting; it is separate from
   lint policy.
5. CI flags (for example `cargo clippy -- -D warnings`) and environment
   `RUSTFLAGS` can tighten enforcement beyond the manifest tables; check CI
   before declaring the real gate.

Treat the combination of manifest tables plus CI flags as the repository's
real lint policy. Do not present the bundled starter as active policy when
any explicit policy already exists.

## Toolchain Floor Awareness

- The manifest `[lints]` table requires a toolchain generation that supports
  it; verify the repo's minimum supported Rust version before recommending
  it.
- For repos below that floor, keep lint levels in CI flags and recommend the
  manifest table as part of the upgrade path.

## What Counts As Real Policy

1. the discovered `[lints]`/`[workspace.lints]` tables and their levels
2. `clippy.toml` settings
3. CI lint invocations and deny levels
4. inline lint-expectation or narrowly scoped allow attributes with reasons,
   as bounded local exceptions

## Starter Adoption (Reviewed Edit, Not A Script)

The starter lives at `assets/lints-template/Cargo-lints.toml`. Its merge
target (`Cargo.toml`) always already exists, so this skill intentionally
ships no scaffolding script: adoption must stay a deliberate, reviewed edit.

Adopt it only when:

1. no explicit lint policy exists in manifests, `clippy.toml`, or CI, and
2. the adopting repository wants this catalog's starter baseline

Adoption steps:

1. for workspaces, place the table contents under `[workspace.lints]` in the
   root manifest and add `[lints] workspace = true` to member crates
2. for single crates, place the contents under `[lints]` in `Cargo.toml`
3. show the resulting diff to the user before finalizing
4. run the repo's clippy command and review new findings together instead of
   silencing them wholesale

## Adaptation Points After Adoption

1. tune lint levels to repo noise tolerance; promote to `deny` only where the
   team agrees
2. relax test-only ergonomics (for example unwrap-style lints) with scoped,
   justified attributes rather than global allows
3. wire the clippy command into the repo's task runner or CI so the policy is
   actually enforced
4. document the lint policy decision where the repo keeps its engineering
   conventions
