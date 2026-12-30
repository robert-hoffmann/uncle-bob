# Uncle Bob repository

This repository authors and validates portable engineering skills. Installed
instructions live in `.agents/skills/`; the optional teaching agent lives in
`.github/agents/`. Root tooling and maintenance notes are not part of that payload.

## Editing

- Keep each skill independently useful. Load guidance relevant to the task;
  there is no always-loaded skill or required reference chain.
- Use `ub-authoring` for skill changes. Preserve essential technical constraints
  while removing instructions that add no useful decision guidance.
- Implement against the target project's supported versions and configuration.
  Verify volatile API or host behavior against official documentation when needed;
  ordinary edits do not require a migration or latest-version comparison.
- Keep portable instructions free of factory paths, required custom agents, and
  model-specific research. Put dated evidence in `maintenance/`.
- Update the catalog, metadata, and affected public docs with behavior changes.
  Public docs describe installed use; repository controls belong here or in README.
- For substantial rewrites, give independent reviewers explicit acceptance
  criteria. A blocking finding needs wording, a realistic scenario, and a material
  consequence. Preserve valid alternative solutions; style preferences do not block.

## Validation

Prefer the existing Task wrappers; use `uv run python` for repository Python
scripts and tests. Use configured tooling rather than imposing formatting by hand.

- `task check`: lint, catalog, metadata, paths, skill schema and portability,
  and repository-maintenance tests.
- `npm run check:docs-sync`: skills, agents, public documentation, and local links.
- `npm run docs:build`: public pages, navigation, and build configuration.

Run the relevant checks before completing changes. Report actual failures or
unavailable checks and their implications. No custom workflow directories,
approval ceremonies, or governance records are required.

## Skills

| Skill | Responsibility | Path |
| --- | --- | --- |
| ub-quality | Design, scope, documentation, verification, and test review | `.agents/skills/ub-quality/SKILL.md` |
| ub-authoring | Skill descriptions, instructions, references, scripts, and assets | `.agents/skills/ub-authoring/SKILL.md` |
| ub-customizations | Host-specific hooks and MCP configuration | `.agents/skills/ub-customizations/SKILL.md` |
| ub-python | Python runtime, boundaries, errors, typing, and tooling | `.agents/skills/ub-python/SKILL.md` |
| ub-ts | TypeScript runtime, module resolution, and consumer contracts | `.agents/skills/ub-ts/SKILL.md` |
| ub-css | Cascade, tokens, layout, accessibility, and browser targets | `.agents/skills/ub-css/SKILL.md` |
| ub-vuejs | Vue components, reactivity, watchers, and hydration | `.agents/skills/ub-vuejs/SKILL.md` |
| ub-nuxt | Nuxt rendering, data, server/client boundaries, and layout | `.agents/skills/ub-nuxt/SKILL.md` |
| ub-tailwind | Tailwind build integration, sources, and migrations | `.agents/skills/ub-tailwind/SKILL.md` |

## Agents

| Agent | Responsibility |
| --- | --- |
| ub-teacher | Optional explanation-first code walkthroughs |
