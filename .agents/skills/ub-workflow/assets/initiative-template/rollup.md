# Initiative Rollup Capsule

Status: not started

## Purpose

Use this file as the compact cross-sprint durable-summary capsule for the
initiative.

Keep raw sprint proof in each sprint's `./evidence/` folder, execution intent
in each `./sprint.md`, and running sprint decisions in each `./decision-log.md`.
Use this file only for durable truth a future reader should not have to
reconstruct from every sprint directory.

## Current Snapshot

- Read `./README.md` for live phase, gate, blockers, and next step.
- Read `./roadmap.md` for current position and active or next sprint routing.
- Update this file only when a sprint materially changes cross-sprint durable
  truth, direction, risks, deferrals, or validation posture.

## Durable Truth

- Record durable product or initiative truth that later work should preserve.
- Point to the owning sprint artifact when detail matters.

## Major Decisions

- Record cross-sprint decisions that later work should preserve.
- Summarize why the decision mattered and point to the owning sprint artifact
  when that adds useful detail.

## Cross-Sprint Risks And Deferrals

- Record risks, deferrals, or follow-up conditions that span more than one
  sprint.
- Keep sprint-local issues in the owning sprint unless they materially affect
  later work.

## Validation Rollup

- Summarize major initiative-level validation signals and where they live.
- Point to owning sprint `evidence/` folders instead of copying raw logs into
  this file.

## Historical Lookup

- Sprint scope: `./sprints/*/sprint.md`
- Sprint decisions: `./sprints/*/decision-log.md`
- Sprint result: `./sprints/*/closeout.md`
- Sprint validation detail: `./sprints/*/evidence/`
- Supportive discovery: `./research/`
- Exceptions: `./exceptions/`

## Update Rules

Do not add routine sprint chronology here. Update this file only when
cross-sprint durable truth, major decisions, risks, deferrals, or validation
posture changed.
