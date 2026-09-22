# Uncle Bob

Compact engineering guidance for capable coding agents: nine portable skills and
an optional teaching agent. The package adds technical failure checks, design
judgment, and meaningful verification while leaving implementation choices to the
agent and the project.

Use the skills relevant to the task. Descriptions support discovery; deeper
references load for specific problems. There is no mandatory all-skills baseline,
project-management directory, or fixed response template.

## What's Included

| Skill | Purpose |
| --- | --- |
| ub-quality | Design, scope, documentation, verification, and test review |
| ub-authoring | Skill descriptions, instructions, references, scripts, and assets |
| ub-customizations | Host-specific hooks and MCP configuration |
| ub-python | Python runtime, boundaries, errors, typing, and tooling |
| ub-ts | TypeScript runtime, module resolution, and consumer contracts |
| ub-css | Cascade, tokens, layout, accessibility, and browser targets |
| ub-vuejs | Vue components, reactivity, watchers, and hydration |
| ub-nuxt | Nuxt rendering, data, server/client boundaries, and layout |
| ub-tailwind | Tailwind build integration, sources, and migrations |

| Agent | Purpose |
| --- | --- |
| ub-teacher | Optional explanation-first walkthroughs adapted to the reader |

## Use

- “Review these tests with `ub-quality`; identify meaningful gaps.”
- “Use `ub-ts` to fix the published package's Node import failure.”
- “Use `ub-authoring` to create a skill with a small conversion script.”
- “Use `ub-customizations` to configure an MCP server for my editor.”

Work follows a simple loop: understand the outcome, inspect relevant context,
plan when useful, implement, verify, review, and report. Use the host's planning
and persistence. Independent tasks and reviews can use subagents when their
benefit justifies the coordination cost. A compact handoff note is enough when
work needs durable context.

## Install

With the [skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add robert-hoffmann/uncle-bob
npx skills add robert-hoffmann/uncle-bob --list
npx skills add robert-hoffmann/uncle-bob --skill ub-quality ub-python --agent codex
```

GitHub installs use the published branch, not an uncommitted local rewrite. To
review this checkout, use `npx skills add /absolute/path/to/uncle-bob --list` or
vendor the selected directories from `.agents/skills/` into your host's skill
directory. Copy the entire selected directory so references and scripts travel
with it. Do not copy this repository's root `AGENTS.md` or maintenance tooling.

Copilot CLI supports the repository's plugin payload:

```sh
copilot plugin install robert-hoffmann/uncle-bob
```

The plugin includes `.github/agents/ub-teacher.agent.md`. The skills CLI installs
skills; it does not promise to install this Copilot custom agent. Other hosts
need their own agent-profile format. See the [installation guide](docs/install.md).

Optional documentation and column-alignment conventions can be enabled in your
project's root `AGENTS.md`. Formatter configuration changes are separately
configurable. Keep the [setup README and example](.agents/skills/README.md) beside
manually copied skills. It is documentation for the installer; the payload
contains no `AGENTS.md` that could activate project instructions accidentally.

## Updating from the larger catalog

`ub-workflow` and `ub-governance` are retired. Use the native host planner and
`ub-quality` for engineering/test review. Use `ub-authoring` for all skill creation
and editing; `ub-customizations` now handles hooks and MCP configuration only.

Install or update the retained skills, then inspect every project/global skill
location and symlink used by your host. Copied installations may retain removed
skills. Remove only the old package-owned `ub-workflow` and `ub-governance` skill
directories, after preserving local modifications. Refresh agent discovery and
verify the nine-skill catalog. Do not delete downstream `.ub-workflows/` history,
ADRs, project rules, or customizations merely because this package no longer
generates them. Full migration steps are in the [installation guide](docs/install.md).

## Repository maintenance

The source payload is `.agents/skills/` plus the optional `.github/agents/` file.
`docs/` explains installed behavior. `scripts/`, `tests/`, `maintenance/`, root
configuration, and CI are authoring-factory resources and are not skill dependencies.

```sh
uv sync --group dev
npm ci
task check
npm run check:docs-sync
npm run docs:build
```

The checks preserve catalogs, metadata, schemas, portable references, and public
documentation links. They do not attempt to infer test quality from test names
or assertion spellings. See [the simplification record](maintenance/simplification/README.md)
for dated research and review calibration, and [the results](maintenance/simplification/RESULTS.md)
for the bounded pilot, installation checks, and their limitations.
The [optional conventions record](maintenance/project-conventions/README.md)
documents the later documentation/alignment settings and their focused Astra checks.

## License

[MIT](LICENSE).
