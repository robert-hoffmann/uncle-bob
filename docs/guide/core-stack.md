# Engineering guidance

`ub-quality` covers design choices, documentation, scope, and verification.
It favors simple solutions and abstractions that represent a shared responsibility,
while preserving public contracts and non-obvious domain constraints.

Testing guidance loads when choosing validation for behavior changes or reviewing
tests. Useful tests exercise the behavior being proved. Appropriate boundary
stubs, interaction assertions, snapshots, and crash regressions can be legitimate;
neither test counts nor assertion syntax establish quality.

`ub-authoring` creates and edits reusable skills. `ub-customizations` configures
hooks and MCP for a particular host. They have distinct everyday loading paths;
a task creating both a skill and a new integration may use both.

For substantial work, a focused independent review can add confidence. Reviewers
inspect the actual artifact against concrete outcomes; they can return no finding.
Repair loops resolve material gaps and recheck affected behavior. Parallel work
needs independent responsibilities and one owner for integration. Coupled work
can be better served by a single owner. These are choices, not a ceremony applied
to every change.
