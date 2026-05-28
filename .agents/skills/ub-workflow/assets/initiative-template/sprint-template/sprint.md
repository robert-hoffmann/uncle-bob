# Sprint PRD

## Machine-Derived Context

- Sprint: `REPLACE_SPRINT_TITLE`
- Goal: REPLACE_SPRINT_GOAL
- Depends on: `REPLACE_SPRINT_DEPENDS_ON`
- Validation focus: REPLACE_SPRINT_VALIDATION_FOCUS
- Evidence folder: `REPLACE_SPRINT_EVIDENCE_FOLDER`
- Planned subtasks:
REPLACE_SPRINT_SUBTASKS

## Summary

This sprint advances `REPLACE_SPRINT_TITLE` by pursuing the roadmap goal
`REPLACE_SPRINT_GOAL`.

Use the machine-derived context above as the fixed starting point for the
sprint-specific plan below.

## Scope

REPLACE_SPRINT_SCOPE_ITEMS

## Execution Slices

REPLACE_SPRINT_EXECUTION_SLICES

## Dependencies

1. Roadmap dependency: `REPLACE_SPRINT_DEPENDS_ON`
2. Confirm any repository facts, prior sprint outputs, or external constraints
 that materially affect execution before the sprint begins.
3. REPLACE_PREVIOUS_HANDOFF_NOTE

## Repository Truth At Sprint Start

1. Record the concrete repository truth this sprint depends on before
 execution begins.
2. Capture the code, docs, tests, or metadata state that matters most.
3. Use pending handoff notes only when the previous sprint closeout can still
 change what this sprint should assume.

## Project Evolution Gate

1. Record project evolution mode. Default to `forward-only` unless a reviewed
   compatibility-preserving decision exists.
2. If this sprint touches a contract, schema, API, package layout, plugin
   architecture, runtime boundary, host/gateway boundary, import boundary, or
   architecture decision, list every repo-owned impacted implementation.
3. In forward-only mode, every impacted implementation must be converted,
   removed, or explicitly operator-deferred before closeout.
4. Use `contract rollout` when a new or changed contract governs existing
   repo-owned implementations. Use `reference extension` only when no current
   repo-owned implementation is governed by the new contract.
5. Do not use `where practical`, `selected packages`, `in scope`,
   `transitional`, or `preserve fallback` unless paired with a concrete
   inventory item and explicit operator deferral.

## Chosen Path

Write the sprint-specific implementation path here before execution begins.
Anchor it in the roadmap goal, validation focus, and current repository truth.

## Rejected Alternative

Record one rejected alternative with concise pros and cons before execution
begins.

## Affected Areas

1. Record the likely affected files, modules, systems, or docs.
2. Add another affected area if needed.
3. Save sprint evidence under `REPLACE_SPRINT_EVIDENCE_FOLDER`.
4. Keep sprint-scoped execution decisions in `./decision-log.md`.

## Validation Plan

1. Roadmap validation focus: REPLACE_SPRINT_VALIDATION_FOCUS.
2. Save sprint evidence under `REPLACE_SPRINT_EVIDENCE_FOLDER`.
3. Prepare `REPLACE_SPRINT_EVIDENCE_FOLDER/index.md` as the first-stop
   evidence router.
4. Add concrete commands or checks for this sprint.
5. Add the documentation or synchronized-artifact checks required before this
   sprint can close.
6. Add TG001-TG005 or equivalent deterministic test-signal checks when tests
   will change.
7. If the Project Evolution Gate is triggered, add full-inventory validation
   proving every impacted repo-owned implementation was converted, removed, or
   explicitly operator-deferred.

## Mode-Specific Start Checkpoint

1. Record the active interaction mode for this sprint before execution begins.
2. Write the exact pre-sprint preview that should be surfaced to the user
   before work starts, including an explicit statement that the sprint has not
   started yet and what the sprint would do if started now.
3. If the active mode is `reviewed`, follow the canonical reviewed-mode
   pre-sprint preview pattern defined in the `ub-workflow`
   `workflow-contract.md` reference.
4. If the active mode is `reviewed`, record any question that changes the
   sprint path before the explicit approval checkpoint.
5. If the active mode is `reviewed`, record the later explicit approval as the
   event that starts execution and, when used, sets `sprint_start_ready: pass`;
   do not create a second start prompt.
6. If the active mode is `reviewed` and the sprint is non-trivial, record at
   least two plausible implementation paths with concise pros and cons plus a
   recommended path marked `(*)`.
7. If the active mode is `reviewed` and the sprint is non-trivial, structure
   the user-facing preview in this order:
   `What Repo Truth Says`, `Inference`, `Implementation Paths`,
   `Recommendation`, `Questions That Change The Sprint Path`,
   then the explicit approval boundary.
8. If the active mode is `reviewed` and the sprint is non-trivial, do not
   lead the preview with artifact-update or validation bookkeeping unless that
   bookkeeping is itself the repo truth that materially changes the sprint.
9. If the active mode is `reviewed`, follow the shared `ub-authoring`
   choice-question contract when questions are needed and preserve the same
   decision structure inside the sprint preview.
10. If the active mode is not `reviewed`, record why a pre-execution stop is
   not required for this sprint.
11. Record the expected post-execution reporting shape so the closeout can
   recover it without relying on chat history.

## Context Receipt

Record the smallest artifact set loaded for the reviewed preview or sprint
start. Include loaded artifacts, skipped surfaces, source-pack fanout, evidence
files opened, and budget exceptions when the host overlay defines context
budgets.

## Evidence Index Expectation

This sprint should create or update `REPLACE_SPRINT_EVIDENCE_FOLDER/index.md`
when validation, live smoke, audit, or command evidence is produced. The index
should summarize evidence, point to focused files, state redaction posture, and
name the closeout or broader artifact that consumed the proof.

## Reviewability Check

1. Confirm each execution slice is independently understandable.
2. Confirm each execution slice names acceptance and verification rather than
   leaving success implicit.
3. Confirm dependencies and likely touched areas are explicit where they
   materially affect planning or review.
4. Confirm the sprint plan is richer than the roadmap without simply copying
   roadmap content verbatim.
5. Confirm triggered Project Evolution Gate work has an impact inventory and
   cannot close from sample-only or fixture-only proof.

## Exit Criteria

1. The sprint-specific plan is concrete enough to execute without chat history.
2. The final validation requirements are explicit.
3. The documentation or synchronized-artifact completion requirement is
 explicit.
4. Triggered Project Evolution Gate inventory items are all converted, removed,
   or explicitly operator-deferred.

## Final Audit Checklist

Use this checklist only when this sprint is the final audit sprint.

- [ ] roadmap scope was actually executed or explicitly deferred
- [ ] no material work was silently skipped
- [ ] initiative-level validation is recorded and traceable
- [ ] relevant documentation and synchronized artifacts reflect the shipped behavior
- [ ] follow-up audit or refactor decisions were captured
- [ ] `retained-note.md` is ready to record the final state

## Handoff Expectation

1. Record what the next sprint should read first.
2. Record what the next sprint should do first.
3. REPLACE_NEXT_HANDOFF_NOTE

## Definition Of Done

This sprint is done only when all of the following are true:

1. planned functionality is complete or explicitly blocked
2. known in-scope issues are documented
3. required validation is run or explicitly deferred
4. relevant documentation and synchronized artifacts are updated or explicitly marked unchanged
5. validation evidence is recorded and traceable through
   `REPLACE_SPRINT_EVIDENCE_FOLDER/index.md` when evidence exists
6. context receipt and broader writeback expectations are satisfied when the
   host overlay requires them
7. governance bridge requirements are satisfied or explicitly marked not
   applicable
8. triggered Project Evolution Gate inventory items are converted, removed, or
   explicitly operator-deferred
9. compatibility-preserving paths have a reviewed reason, removal path when
   temporary, and tests proving both old and new behavior
10. closeout is current and resumable
11. decision-log is current enough for the next sprint or final audit to trust it
