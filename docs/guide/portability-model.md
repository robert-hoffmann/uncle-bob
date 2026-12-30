# Portable payload and host boundaries

The portable unit is a skill directory with its `SKILL.md` and owned resources.
Relative reference links travel with that directory. Skills do not depend on this
repository's CI, Taskfile, maintenance scripts, research reports, or optional agent.

Hooks and MCP configuration are host-specific. `ub-customizations` identifies the
target host and consults its supported schema. The same JSON shape or hook event
name should not be assumed to work in every host.

The teaching agent is a separate optional payload. Its profile format may need
adaptation outside Copilot. The portable skills leave the host free to supply
planning, persistence, review, and delegation tools.

Use [installation and migration guidance](../install.md) to keep copied resources
complete and remove retired skill discovery entries without deleting project history.
