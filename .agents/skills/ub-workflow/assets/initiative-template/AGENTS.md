# Initiative Root — AGENTS.md

## Scope

Applies to this initiative root and its descendants.

## Local Rules

- `README.md` owns live phase, gate, blockers, and next action.
- `roadmap.md` owns current position, active or next sprint routing, candidate
  queue, dependency posture, and evidence-folder pointers.
- `rollup.md` owns compact cross-sprint durable truth, not sprint chronology.
- Read `README.md` first when resuming work, then `roadmap.md`.
- Treat each sprint's `sprint.md` as a standalone sprint PRD.
- Treat each sprint's `decision-log.md` as the running sprint-level memory
  surface.
- Do not assume the master `prd.md` must be open to execute a sprint.
- Keep sprint execution sequential unless the roadmap explicitly says
  otherwise.
- Keep a final audit candidate visible in the roadmap until initiative
  completion.
- Keep `research/` supportive and bounded; do not use it as a general sprint
  note store.
- Keep `exceptions/` for explicit exception records only.

## Resume Order

1. `./README.md`
2. `./roadmap.md`
3. `./rollup.md` only when cross-sprint durable truth is needed
4. the latest sprint `closeout.md`
5. the active or next sprint `sprint.md`
6. the active sprint `decision-log.md` when it materially affects execution
7. `./prd.md` only if needed for additional initiative-level context

## Update Discipline

- Update `roadmap.md` only when current position, active or next sprint
  routing, candidate ordering, dependency posture, or evidence-folder pointers
  changed.
- Update `rollup.md` only when a sprint materially changes cross-sprint
  durable truth, major risks, deferrals, or validation posture.
- Update `README.md` when blockers, phase, gate, or next step changes.
- Keep the active sprint's `decision-log.md` current during execution.
- Keep the active sprint's `closeout.md` and evidence current before stopping
  work.
- Do not create sprint folders until `roadmap_ready: pass`.
- Create sprint folders from the canonical `ub-workflow` sprint template only
  for the active or next sprint unless the operator explicitly requests bulk
  materialization.
- Record the user's follow-up audit or refactor decision before closing the
  initiative.
