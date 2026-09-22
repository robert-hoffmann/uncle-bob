# Installation and updates

Install the complete collection with the [skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add robert-hoffmann/uncle-bob
```

Inspect the catalog or select the skills and host you need:

```sh
npx skills add robert-hoffmann/uncle-bob --list
npx skills add robert-hoffmann/uncle-bob --skill ub-quality ub-python --agent codex
```

Remote installation uses the published repository. To try a reviewed local
checkout, replace the repository name with its absolute local path. You can also
copy whole selected skill directories into the discovery directory supported by
your host. Include their references, scripts, and assets; do not copy the factory's
root instructions or validation tooling.

## Project conventions

To enable richer documentation and column alignment, install `ub-quality` and
append this to your project's root `AGENTS.md`, preserving existing instructions:

```md
## Uncle Bob conventions

For source-code edits and reviews, use the installed ub-quality skill.
- Documentation: explicit
- Alignment: columns
- Alignment tooling: propose

Apply enabled conventions to touched code and related groups, following the
corresponding guides in ub-quality.
```

These are agent instructions, not settings parsed by the host. If your host uses
a different project-instruction file, include or import this guidance there.
Verify instruction discovery; start a new session if the host loads it at startup.

Omit either convention to keep its baseline, or use `Documentation: standard`
and `Alignment: project`. Standard documentation still preserves important
contracts and rationale. Scope settings in plain language, for example:
“For `ui/`, use `Alignment: project`; keep `Documentation: explicit`.”

`Alignment tooling: preserve` keeps the formatter/linter configuration. If it
conflicts with alignment, the agent follows tooling and reports the conflict.
The example selects `propose`: on a real conflict, the agent inspects installed
tools and effective configuration, recommends viable options with tradeoffs,
and provides a concrete configuration example where supported. It asks the user
to choose unless an existing explicit decision resolves the conflict. Configuration
remains unchanged until that choice is authorized; unaffected work continues. An already
compatible setup needs no proposal or approval discussion.
Choose `Alignment tooling: adapt` to authorize supported configuration changes
within the affected scope, verified with normal project commands. This does not
authorize replacing tools, adding dependencies, or broadly disabling formatting.
The setting has no effect unless column alignment is enabled.

For manual installation, keep `.agents/skills/README.md` beside the copied skill
directories as a setup reminder. The example belongs in your project's root
instructions; no `AGENTS.md` is provided inside the skills payload. The optional
guides load only for enabled or explicitly requested conventions; setup does not
trigger a repository-wide rewrite.

## Optional teaching agent

Copilot CLI can install the plugin with its optional `ub-teacher` agent:

```sh
copilot plugin install robert-hoffmann/uncle-bob
```

The skills CLI distributes skills, not a portable custom-agent profile. Installing
`ub-teacher` in another host requires adapting its profile to that host's supported
format. Skills do not require the teaching agent.

## Updating an existing installation

First preserve local modifications and identify the project/global discovery
locations, managed copies, and symlinks your host uses. Use your installer's update
command for managed installations; for reviewed vendored copies, replace only
package-owned retained skill folders with their new complete directories.

Removed skills can survive an update that only copies new files. After updating:

1. Inspect each active skill location for `ub-workflow` and `ub-governance`.
2. Preserve any local changes before removing those two package-owned directories
   or their discovery symlinks. Do not follow symlinks and delete unrelated sources.
3. Remove obsolete package routing instructions from your project instructions;
   preserve your own requirements and decisions.
4. Refresh discovery or start a new session. The complete package advertises nine
   skills. Check for duplicate old copies if the retired skills still appear.

Do not delete your `.ub-workflows/` history, ADRs, evidence, or customizations as
part of updating skills. The package no longer manages these artifacts, but they
may contain project decisions worth keeping. Archive or migrate them deliberately.

## Replacement invocations

| Previous use | Current approach |
| --- | --- |
| `ub-workflow` planning and persistence | Native host planning; compact handoff note when needed |
| `ub-governance` testing or code-quality review | `ub-quality`, with testing guidance when relevant |
| Custom ADR, claim, or evidence gates | Follow your project's own decision and release policies |
| `ub-customizations` to create or edit a skill | `ub-authoring` |
| `ub-customizations` for hooks or MCP | Same invocation, scoped to the target host |

Examples: “Use `ub-quality` to review the tests for this fix”; “Use `ub-authoring`
to package this script as a skill”; “Use `ub-customizations` to configure this
MCP server for VS Code.” Ordinary application work can select technical skills
automatically through their descriptions.
