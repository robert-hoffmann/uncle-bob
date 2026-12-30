# ub-python: Python runtime and contracts

Use this skill for Python implementation, typing, data validation, packaging,
and tooling. It implements against the supported runtime and actual project
configuration, without making an ordinary edit into an upgrade.

The important boundaries are between static types and runtime data, transport
parsing and domain behavior, resource ownership and cleanup. External inputs need
validation; exception causes should survive; cancellation should propagate as
intended. Async code must not accidentally block the event loop.

“Use `ub-python` to fix cancellation in this worker and verify cleanup.”
“Review whether this file parser validates its actual input contract.”

The optional Ruff reference explains config discovery and requested scaffolding.
Its helper copies a starter without installing tools or rewriting CI; local
runtime, import layout, and active lint policy still need adaptation. No prescribed
application layering or universal model library is imposed.

Source: `.agents/skills/ub-python/SKILL.md`.
Conditional detail: `.agents/skills/ub-python/references/ruff-config-resolution.md`.
