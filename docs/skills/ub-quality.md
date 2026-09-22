# ub-quality: Design and verification

Use this skill for design tradeoffs, refactoring, maintainability, and test review.
It favors simple solutions, stable abstractions, compatible public contracts, and
focused changes. Project formatting governs presentation; documentation preserves
contracts, domain constraints, and reasons that code alone cannot explain.

Projects can enable deeper conventions in their root `AGENTS.md`:
`Documentation: explicit` loads the documentation guide, and `Alignment: columns`
loads the column-alignment guide for source edits or reviews in scope. Enabled
conventions are requirements for touched code. `Alignment tooling: preserve`
keeps formatter configuration and surfaces conflicts. `propose` inspects the
installed setup and presents concrete options for the user's choice before
configuration changes. `adapt` authorizes scoped, supported adjustments, followed
by the normal checks. The settings
are instructions for the agent, not a host configuration parser. See
[project setup](../install.md#project-conventions).

The testing reference loads for behavior changes or test review. It asks whether
a test exercises the real behavior being claimed. A reported defect should be
reproduced through its actual failing path where feasible. Boundary doubles,
interaction assertions, snapshots, and crash regressions are valid when they
express the relevant contract. Readability matters more than abstracting every
repeated setup line.

“Use `ub-quality` to review this retry implementation and its tests.”
“Review whether this abstraction makes the two callers easier to maintain.”

Small documentation edits need proportionate checks. Subagents and fresh reviews
are conditional tools for substantial independent work. Reviewers inspect actual
artifacts and concrete criteria; accepted material findings drive repairs, and
unresolved issues remain visible. No automatic critic, form, or numeric grade is
required for every change.

Source: `.agents/skills/ub-quality/SKILL.md`.
Conditional detail: `.agents/skills/ub-quality/references/testing.md`.
Optional conventions: `.agents/skills/ub-quality/references/documentation.md`
and `.agents/skills/ub-quality/references/alignment.md`.
