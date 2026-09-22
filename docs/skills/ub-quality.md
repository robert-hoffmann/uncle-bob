# ub-quality: Design and verification

Use this skill for design tradeoffs, refactoring, maintainability, and test review.
It favors simple solutions, stable abstractions, compatible public contracts, and
focused changes. Existing formatters govern presentation; documentation preserves
contracts, domain constraints, and reasons that code alone cannot explain.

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
