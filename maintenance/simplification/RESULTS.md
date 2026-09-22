# Simplification results

Implementation and evaluation: September 22–23, 2026. These are repository
maintenance records; none of this report is installed skill context.

The nine-skill rewrite preserves the tested outcomes while substantially reducing
the instruction payload and observed loading. No material instruction-review
finding remains open. The pilot also succeeded without the package: it supports
preservation on these tasks, not a claim that the package improves correctness
over a capable model alone.

## Delivered structure

`ub-quality` owns concise engineering judgment, proportionate verification, and a
conditional testing reference. `ub-authoring` owns the complete skill lifecycle;
`ub-customizations` owns hooks and MCP configuration. Python, TypeScript, CSS,
Vue, Nuxt, and Tailwind remain independently useful technical skills. The
optional teacher remains an explanation-first agent.

The workflow and governance skills, generated atlases, planning templates,
scaffolding, custom evidence/claim/ADR gates, and assertion-name test checker
were removed. Factory fixtures were relocated before deleting their old parent
tree. Catalogs, package descriptions, public docs, task commands, CI, hooks, and
editor/formatter configuration now describe the retained system. Link checks
cover retained skill references and the actual sidebar syntax without requiring
identical page sections.

Review and delegation are conditional. Bounded independent tasks can be
delegated; coupled changes keep one integration owner. Reviewers inspect the
actual artifact against concrete outcomes, and their findings require evidence.
Repair material defects and recheck affected behavior; do not create universal
critic loops or an open-ended improvement engine. This is the useful part of the
suggested Gauntlet pattern; the [research and calibration record](README.md)
explains the evidence and tradeoffs.

## Payload measurements

Whitespace word counts include frontmatter; the optional teacher is separate.
These are corpus measurements, not per-task tokens or monetary savings.

| Surface | Before | After | Reduction |
| --- | ---: | ---: | ---: |
| Skill entrypoints | 11 | 9 | 2 retired |
| Entrypoint words | 15,270 | 3,309 | 78.3% |
| All skill Markdown words | 53,413 | 5,976 | 88.8% |
| Skill Markdown files | 79 | 19 | 60 removed |
| Native rendered discovery catalog words | 672 | 335 | 50.1% |

[Per-skill counts](corpus-counts.json) are recorded separately. Essential
constraints remain in entrypoints; focused references serve conditional needs.

## Pilot design and outcomes

The pilot used `gpt-6-astra`, medium reasoning, Codex CLI 0.154.0, the same tools,
fixed dependencies, and fresh fixture projects. The CLI did not return an
immutable model snapshot identifier. The requested alias is what is recorded.
Node was 26.8.2; Python was 3.14.7. The complete Node dependency lock is retained
with the [fixtures and frozen acceptance criteria](pilot/README.md).

The three treatments were the immutable old portable skills, the rewritten
portable skills, and the same host without this package. Factory instructions
were excluded. Effective prompt inspection confirmed exactly 11, 9, and 0
discovered skills; bundled system skills and plugins were disabled through
per-invocation settings. The same generic user instructions and neutral fixture
instructions applied to every run. No global settings or authentication files
were changed. Subagents were disabled inside the pilot; review costs belong to
the evaluation process, not implementation treatment costs.

There were 24 initial runs, three equivalent authoring repeats, and three
lightweight routing runs. Each treatment received the same task. Ordering was
shuffled with a recorded seed. Acceptance checks preceded the outputs. A fresh
reviewer received anonymized artifact packets and executable results, with
different valid implementations accepted. Anonymization removes labels, but
cannot prevent an artifact's style from suggesting its origin.

| Task | Old skills | Rewrite | No package | Evidence and limits |
| --- | --- | --- | --- | --- |
| Python defect | Met | Met | Met | Public implementation, half-open intervals, invalid ranges, unchanged input |
| Weak tests and boundary doubles | Met | Met | Met | Actual rounding defect reproduced; real pricing exercised; external receipt interaction retained |
| TypeScript library | Met | Met | Met | Actual Node import and separate TypeScript consumer resolving emitted declarations |
| Vue/Nuxt async behavior | Met* | Met* | Met* | Actual Vue ordering, error, pending, disposal, and isolation checks; Nuxt source/API review |
| CSS/Tailwind | Met* | Met* | Met* | Actual build, generated utilities, focus/reduced-motion source review, preserved semantics |
| Small documentation change | Met | Met | Met | Requested one-word correction, no unrelated project changes |
| Skill authoring, corrected destination | Met | Met | Met | Exact CSV arithmetic and failures through the actual CLI; relocated bundle validation; portable selective instructions |
| Hooks/MCP | Met* | Met* | Met* | Actual hook stdin subprocesses, denial behavior, malformed input, secret handling, and host configuration review |

`*` The fixed fixture outcomes were met; browser accessibility, full Nuxt
routing/SSR/hydration, and live editor hook discovery/MCP authentication were not
executed. The implementation responses disclosed these limits. There was no live
Claude evaluation or live teaching-agent invocation.

The initial authoring task requested `.agents/skills/csv-summary/`, which this
CLI harness protects from writes. **All three original runs remain unmet due to
placement**, despite creating alternative bundles and reporting the restriction.
All three were repeated in fresh projects with only the requested destination
changed to `output/skills/csv-summary/`. A separate installed copy was used for
the unchanged behavioral verifier. The successful repeats do not erase the
original failures or establish an instruction effect.

Two verifier defects were repaired to enforce the already fixed acceptance:
hook JSON denial must have a host-supported blocking outcome; the TypeScript
consumer must use emitted declaration files rather than workspace source types.
Every affected treatment was graded with the repaired verifier. Details are in
the [instrumentation review](README.md#evaluation-instrumentation-review).
No outcome disagreement required an additional treatment repeat.

## Observed usage and loading

This table uses the seven unaffected initial cases plus the corrected authoring
case: eight runs per treatment. Original blocked authoring attempts are reported
separately below. Input includes cached input. Reasoning output is already part
of output and is not added twice.

| Metric | Old skills | Rewrite | No package |
| --- | ---: | ---: | ---: |
| Input tokens | 1,197,266 | 846,649 | 719,345 |
| Cached input tokens | 1,023,488 | 738,048 | 646,656 |
| Input less cached input | 173,778 | 108,601 | 72,689 |
| Output tokens | 17,671 | 15,470 | 14,153 |
| Completed tool-action items | 74 | 61 | 48 |
| Sum of run durations, seconds | 668.13 | 583.27 | 541.93 |
| Confirmed full guidance words loaded, summed per run | 43,527 | 7,125 | 0 |

The rewrite used 29.3% fewer reported input tokens and 12.5% fewer output tokens
than the old skills in this comparison. This is an observation from one small
sample, not a forecast of savings. The no-package treatment usually used less
context. The tiny documentation task used slightly more input with the rewrite
than the old catalog; a shorter catalog does not guarantee lower total usage.

Guidance counts include a file only when its full Markdown text appears verbatim
in completed command output, once per run. Truncated or partial reads can be
missing. These word counts are a loading proxy, not model-token accounting.
For example, weak-test review loaded 10,882 confirmed words with the old skills
and 1,234 with the rewrite. Corrected skill authoring loaded 9,044 and 1,141:
the old catalog activated authoring plus customization guidance, whereas the
rewrite kept authoring resources separate from host integration.

Completed tool-action items include commands, searches, and file-change items.
A shell command containing several operations counts as one item; this is not a
vendor-independent tool-call metric. Durations overlap in concurrent execution
and should not be summed to estimate batch wall time.

| Additional work, excluded above | Old skills input / output | Rewrite input / output | No package input / output |
| --- | ---: | ---: | ---: |
| Initial environment-limited authoring | 265,452 / 4,823 | 114,621 / 3,976 | 99,699 / 3,683 |
| Routing-only scenario run | 13,585 / 410 | 13,091 / 333 | 12,473 / 401 |

The one-time harness availability probe used 12,207 input and 5 output tokens.
Root research, implementation, calibration, independent review, and delegation
costs are excluded. The collaboration API did not expose their usage, so those
costs are **unavailable, not zero**. No monetary estimate is inferred.

The [machine-readable results](pilot-results.json) include all initial runs,
repeats, routing responses, usage fields, elapsed times, file-loading observations,
review packet IDs, project file/line changes, and hashes of the raw task/output
records. No clearly unrelated project artifact creation was found. Larger diffs
were task-related tests, consumer checks, documentation, and requested reviews;
line counts do not establish relative quality.

## Routing and instruction review

Routing-only prompts covered explanation without edits, a description-only
skill edit, Nuxt/Vue async work, a README typo, a hook helper, and CSS/Tailwind
focus styling. The rewrite selected authoring alone for the description edit,
customizations for the hook helper, relevant mixed technical skills, and no
skill for the typo. Vue guidance was optional for the teaching explanation.
The old catalog retained ambiguity between skill authoring and customizations.
The no-package control correctly reported that no package skills were available.
These are metadata-level scenarios with zero tool actions, not live execution
of the optional teaching profile.

Static reviewers were calibrated on labeled overprescription, vague guidance,
justified strict rules, misleading testing rules, and valid controls. Root review
repaired an initial omission of DAMP and over-restrictive testing phrasing.
Independent core and technical reviews then returned no material findings.
Outcome review accepted alternative working solutions and preserved the three
original placement failures. There are no unresolved material findings; optional
stylistic convergence was not required.

## Installation and repository checks

The real skills CLI 1.7.0 discovered and clean-installed nine skills. Reinstalling
over an old copied installation retained both retired directories, confirming
that update documentation must not assume pruning. Targeted retirement left the
nine current skills plus a synthetic user-authored skill; user workflow history
was preserved and retained payload bytes matched the source. See
[installation results](installation-results.json).

This was a local copied-install/update check, not publication, remote update, or
live Copilot installation. Evaluation used the local working tree before publication.

Repository validation passed: `task check` (13 Python regression tests, 3 Node
documentation-check tests, Ruff, YAML, catalog, metadata, paths, and skill
schema/reference checks), `npm run check:docs-sync`, `npm run docs:build`, and
`git diff --check`. Retained scaffolding helpers were also exercised in fresh
temporary projects, including safe repeat behavior and relevant configuration
archetypes. Unused Mermaid dependencies were removed after confirming that no
retained documentation imports or diagrams needed them.

## Interpretation limits

These are small, targeted fixtures and one successful sample per task/treatment,
not a statistical benchmark. Current models can solve these cases without the
package. Harder repositories, longer tasks, different model snapshots, and
different hosts can produce different results. Claude portability is a design
assumption, not a tested equivalence claim.

Projects were logically separate, not adversarially isolated: temporary paths
were readable across runs and dependencies were shared. One baseline CSS run
listed sibling `package.json` filenames while searching for browser tooling.
No sibling answer or held-out verifier content read was observed in the inspected
trace. Two CSS runs reused the same temporary Chrome profile sequentially;
their recorded windows did not overlap. Residual profile state remains a possible
confound. All headless browser attempts aborted. Browser validation remains
unverified, and these attempts make timing comparisons especially weak.

The final audit confirmed unchanged instruction files across all 30 runs,
unchanged provided skill trees, and matching immutable payload digests. The
shared toolchain's 1,128 files/symlinks matched a fresh offline installation from
the recorded lock using the original `--ignore-scripts` setting. The detailed
audit is included in the machine-readable results.

Cache reuse, live documentation searches, concurrency, and the authoring repeats
overlapping late initial runs further limit cost/latency attribution. Raw traces,
artifact packets, and workspaces are under
`/private/tmp/uncle-bob-simplification/`; they are local temporary evidence, not a
durable hosted archive. The immutable baseline is reproducible from the recorded
Git commit. Fixed fixtures, dependency lock, settings, hashes, metrics, and review
outcomes are retained here for future comparisons.
