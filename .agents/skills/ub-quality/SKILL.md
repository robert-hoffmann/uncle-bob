---
name: ub-quality
description: Review code quality, simplify designs, choose meaningful validation, and apply project documentation or alignment conventions. Use for implementation tradeoffs, refactoring, maintainability, and test reviews.
---

# UB Quality

Keep changes correct, understandable, and proportionate to the problem. Inspect
the affected behavior, callers, project conventions, and existing checks before
choosing an approach.

## Project conventions

Read settings from applicable project instructions, usually the root `AGENTS.md`.
For source-code edits or reviews in their scope:

- `Documentation: explicit` enables [Documentation](references/documentation.md).
- `Alignment: columns` enables [Column alignment](references/alignment.md).

`Alignment tooling: preserve` is the default. `propose` requests setup-specific
options before tooling changes; `adapt` authorizes scoped adjustments. These
modes apply only when column alignment is enabled; the guide defines their scope.

Read the enabled guides before working on affected code. Enabled conventions
are project requirements, not suggestions; check them in the resulting diff.
Absent settings, `Documentation: standard`, and `Alignment: project` use the
baseline below without loading these optional guides. Follow applicable scope
overrides and explicit user instructions. An option does not authorize unrelated
cleanup.

## Engineering judgment

- Prefer the simplest design that satisfies real constraints. Apply KISS,
  YAGNI, single responsibility, and separation of concerns as tradeoffs rather
  than reasons to add layers. Extract stable repeated knowledge; similar-looking
  code alone does not establish a useful abstraction.
- Prefer composition to deep inheritance. Add dependencies when their value
  outweighs maintenance, security, and integration costs.
- Preserve public behavior and compatibility unless the task changes them.
  Implement against supported project versions; verify uncertain or changing
  API details in official documentation instead of prescribing upgrades.
- Follow the project's formatter, linter, and local conventions, including
  explicitly enabled alignment. Resolve tooling conflicts as described in the
  enabled guide. Keep diffs focused; avoid unsolicited style changes, fold
  markers, and file-size quotas.
- Let names and types explain mechanics. Document contracts, domain rules,
  invariants, and non-obvious rationale. Keep meaningful TODOs; remove resolved
  notes without treating comment tags as authorization or proof of completion.
- Validate untrusted data at boundaries, preserve useful error context, and
  keep secrets out of code and logs. Add diagnostics where failures would be
  difficult to investigate; profile before optimizing.

## Validation and review

Use the smallest existing checks that exercise the changed behavior. For
behavior changes or test reviews, read [Testing](references/testing.md).
Documentation and formatting edits need relevant structural checks, not
artificial runtime tests.

Review correctness, failure paths, compatibility, and maintainability before
style. Explain consequential tradeoffs when they help a decision; do not invent
alternatives or mandatory report sections. State what changed, what was
verified, and any material remaining uncertainty.

Use the host's native planning and task tools when they help. Work through a
simple understand, implement, and verify loop, continuing through justified
repairs. When substantial work must continue later, preserve the goal, relevant
decisions, current state, checks, and next step in the host's state or a compact
handoff note.

For substantial work, delegate only bounded tasks that can proceed independently
without overlapping ownership. Keep coupled changes with one owner. A fresh
reviewer can assess the actual artifact against the acceptance criteria and
available evidence; the lead remains responsible for integration and for
checking a reviewer's claims. Repair accepted material findings and rerun the
affected checks. Stop when the criteria pass, an agreed limit is reached, or
further passes make no progress; report unresolved issues. Do not require a
critic, numeric grade, or review loop for every change.
