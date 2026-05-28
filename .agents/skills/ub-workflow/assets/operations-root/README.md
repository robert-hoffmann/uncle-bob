# Initiative Index

This directory is the canonical initiative index for work managed under the
repository operations root.

Start with `operation-guide.md` for the durable workflow SOP, then open the
initiative root you want to work on.

Use each initiative's `README.md` for live phase and next action, then
`roadmap.md` for current position and active or next sprint routing.

If you want to bootstrap a new initiative quickly, use
`uv run python .agents/skills/ub-workflow/scripts/scaffold_initiative.py create --prd-source <path-to-prd>`, replacing `uv run python` with the host repository's local Python runner when `uv` is unavailable.

If you want a bounded planning artifact without opening a full initiative, use
`uv run python .agents/skills/ub-workflow/scripts/scaffold_initiative.py create-spec <slug>`, replacing `uv run python` with the host repository's local Python runner when `uv` is unavailable.

## Active Initiative Roots

REPLACE_ACTIVE_INITIATIVE_ROOTS

## Active Lightweight Specs

REPLACE_ACTIVE_LIGHTWEIGHT_SPECS

## Current State

1. The operation guide lives here as the canonical SOP for initiative work.
2. The scaffold helper can bootstrap the parent operations root and create new initiative roots or lightweight specs on demand.
3. The scaffold helper uses the skill's internal initiative, lightweight-spec, and sprint templates instead of requiring copied local scaffolding directories.
4. Historical initiative roots live under `../archive/`.
