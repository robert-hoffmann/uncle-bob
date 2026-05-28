# Scaffold Helper

Use the helper script when you want deterministic initiative operations instead
of a manual copy workflow.

Prefer `uv run python ...` when `uv` is available or the host repository uses
`uv`. If `uv` is unavailable or the host has a different configured runner,
replace `uv run python` with that local Python runner, such as `python`.

## Commands

1. `uv run python .agents/skills/ub-workflow/scripts/scaffold_initiative.py create --prd-source <path-to-prd>`
2. `uv run python .agents/skills/ub-workflow/scripts/scaffold_initiative.py prepare-sprints <initiative-root>`
3. `uv run python .agents/skills/ub-workflow/scripts/scaffold_initiative.py init-sprints <initiative-root>`
4. `uv run python .agents/skills/ub-workflow/scripts/scaffold_initiative.py archive <initiative-root>`
5. `uv run python .agents/skills/ub-workflow/scripts/check_scaffold_placeholders.py <initiative-root-or-scan-root>`

## What It Does

1. bootstraps `./.ub-workflows/` from the operations-root assets when needed
2. creates dated initiative roots under `./.ub-workflows/initiatives/`
3. copies a provided source PRD into the initiative root as `./prd.md` without rewriting it
4. renders the core placeholders into the initiative control files
5. backfills `rollup.md` into existing initiative roots when that workflow
   memory surface is missing
6. prepares sprint PRDs from roadmap metadata when explicit sprint-pack
   preparation is requested
7. initializes the full sprint set from roadmap path entries on demand
8. backfills additive sprint files such as `decision-log.md` from the
   canonical template into existing sprint directories without overwriting
   prepared sprint content
9. archives completed initiatives on explicit request only
10. synchronizes the initiative-index `README.md` after create and archive
    actions

The current helper does not, by itself, guarantee execution-ready sprint PRDs.
Sprint content preparation remains a separate workflow step that must be
completed before Sprint 01 or any later sprint begins.

When `prepare-sprints` is used, the helper renders roadmap-derived sprint PRDs
with richer execution-slice prompts and leaves only named pending handoff
markers where prior closeout truth may still need to flow forward.

The helper now also prints generated-output placeholder summaries after
`create`, `prepare-sprints`, and `init-sprints`.

Those summaries do not mean the scaffold is broken.
For `create` and `create-spec`, treat the output first as phase-status guidance:
the scaffold can be valid for PRD authoring, PRD review, roadmap planning, or
spec authoring even while later-phase placeholders still exist.
Likewise, `prepare-sprints` and `init-sprints` only prepare the sprint set:
they do not start Sprint 01 or any later sprint by themselves.
Actual sprint execution begins only when the active sprint is explicitly
started.

Use `--strict-placeholders` on `create`, `prepare-sprints`, or `init-sprints`
when required unresolved generated-output placeholders should fail the command.

## Safe Rerun Behavior

The helper is intentionally conservative.

Rules:

1. if the operations root does not exist, `create` bootstraps it automatically
2. if the initiative root already contains files, `create` exits with an error
3. if a sprint directory already exists but is missing core files such as
   `sprint.md`, `closeout.md`, or `evidence/`, `init-sprints` exits with an
   error
4. if a sprint directory already exists and only lacks additive sprint files
   such as `decision-log.md`, the helper backfills those files from the
   canonical template without overwriting existing prepared content
5. if an initiative root predates `rollup.md`, `prepare-sprints` and
   `init-sprints` backfill it from the canonical template
6. `archive` refuses to move incomplete initiatives
7. use `--dry-run` when you want to inspect the resolved action before writing files

## Recommended Usage

```bash
uv run python .agents/skills/ub-workflow/scripts/scaffold_initiative.py create --prd-source ./tmp/todo/parser-performance-prd.md --owner "Platform Team"
uv run python .agents/skills/ub-workflow/scripts/scaffold_initiative.py prepare-sprints ./.ub-workflows/initiatives/2026-04-02-parser-performance
uv run python .agents/skills/ub-workflow/scripts/scaffold_initiative.py init-sprints ./.ub-workflows/initiatives/2026-04-02-parser-performance
uv run python .agents/skills/ub-workflow/scripts/scaffold_initiative.py archive ./.ub-workflows/initiatives/2026-04-02-parser-performance
```

Optional arguments:

- `create --ops-root`: override the default operations root
- `create --initiative-name`: set a display name that differs from the slug
- `create --owner`: record the initial initiative owner
- `create --date`: override the date stamp used in generated paths
- `create --phase`: override the initial initiative phase text
- `create --gate-state`: override the initial workflow gate state
- `create --roadmap-status`: override the initial roadmap status string
- `create --next-action`: override the initial next-action value in
  `README.md`
- `create --prd-source`: copy the source PRD into the initiative root as
  `./prd.md`
- `create --prd-imported`: mark the PRD as already execution-ready after
  copy/import
- `create --strict-placeholders`: fail if generated output still has required
  unresolved placeholders after scaffold creation
- `prepare-sprints --strict-placeholders`: fail if required generated-output
  placeholders remain after sprint preparation
- `init-sprints --strict-placeholders`: fail if required generated-output
  placeholders remain after sprint initialization
- `--dry-run`: report the resolved action without writing files

Placeholder validation:

1. default scope is generated initiative output, not canonical internal
   templates
2. `check_scaffold_placeholders.py --strict` fails only on required findings
3. `PENDING_HANDOFF:` markers and generated closeout prompts remain advisory
4. see `references/placeholder-contract.md` for the exact required-versus-advisory rules

## Follow-On Adaptation

After scaffolding:

1. replace `./prd.md` with the real initiative PRD when it is not already copied yet
2. review or refine `./prd.md` until `prd_ready: pass`
3. shape `roadmap.md` as a compact current-position and candidate-queue
   capsule from the PRD
4. approve the roadmap and record `roadmap_ready: pass` in the initiative
   `README.md`
5. ensure the roadmap includes active or next sprint routing, provisional
   candidates, and a visible final audit candidate
6. prepare only the active or next sprint before it begins, unless the operator
   explicitly asks for bulk sprint materialization
7. review the rendered execution slices so acceptance, verification, and
   dependencies are explicit before implementation begins
8. treat a prepared or initialized sprint set as pre-execution state until the
   active sprint is explicitly started
9. keep sprint-time decisions in each sprint `decision-log.md` and summarize
   durable cross-sprint carry-forward in `rollup.md` only when it changes
10. treat `research/` as supportive discovery and `exceptions/` as bounded
   exception records instead of default note buckets
11. run `init-sprints` when you need directory-only materialization or
    validation of the sprint set
12. use `archive` only after the roadmap checklist, retained note, rollup,
    and initiative status are actually complete
