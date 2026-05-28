# Validation and Completion

Use this reference to decide when each initiative phase is complete enough to
move forward.

## PRD Readiness

`prd_ready` is `pass` only when:

1. the problem is clearly defined
2. goals and non-goals are explicit
3. assumptions, constraints, and unknowns that shape the PRD are explicit
4. the chosen path is justified
5. at least one alternative was evaluated and rejected
6. success criteria are verifiable
7. dependencies and risks are explicit
8. validation expectations name concrete commands or checks where known
9. documentation touch points are explicit
10. governance bridge level is explicit when governance coordination is needed
11. another operator could continue without chat history

## Lightweight Spec Readiness

A lightweight spec is ready only when:

1. the work is explicitly bounded and does not need a full roadmap and sprint
   pack yet
2. the problem, goals, and non-goals are explicit
3. assumptions, constraints, and unknowns are explicit
4. the chosen path is justified
5. at least one alternative was evaluated and rejected
6. validation expectations are concrete instead of implied
7. documentation touch points are explicit when they matter
8. the boundary to direct bounded work and the promotion trigger to a full
   initiative are explicit
9. if the spec was created by promotion, the reason direct bounded work was no
   longer the smallest safe surface is explicit
10. the next action is explicit
11. another operator could continue without chat history
12. the active interaction mode is explicit when the spec will drive
    user-facing or resumable execution behavior

## Research Readiness

`research_ready` is `pass` only when:

1. the current problem or initiative context is grounded enough to support a
   durable PRD
2. open questions that would block PRD authorship are either answered or
   explicitly recorded
3. repository truth checks needed for PRD scope have been completed where known
4. another operator could understand why the initiative exists without relying
   on chat history

## Roadmap Readiness

`roadmap_ready` is `pass` only when:

1. the roadmap exists and is derived from the current `prd.md`
2. current position, candidate ordering, and dependencies are explicit
3. the active or next sprint declares path, goal, validation focus, subtasks,
   and evidence folder
4. a final audit candidate is visible
5. the roadmap is rich enough to prepare the active or next sprint without
   relying on chat history
6. the agent has surfaced a review checklist covering candidate completeness,
   ordering and dependencies, scope boundaries and non-goals, and
   validation/docs expectations
7. the human explicitly approved the roadmap
8. `README.md` points to active or next sprint preparation as the correct next
   step
9. repository-specific validation and documentation expectations are explicit
   where known
10. the initiative interaction mode is explicit in the initiative status
    surfaces when the initiative will drive sprint execution

## Sprint Content Readiness

`sprint_content_ready` is `pass` only when:

1. the active or next sprint has a standalone `sprint.md`
2. the active or next sprint has a `decision-log.md` available for running
   sprint-level memory
3. the active or next sprint has `evidence/index.md` available as the first-stop
   evidence router unless the host overlay explicitly disables evidence indexes
4. the active or next sprint is execution-ready rather than a placeholder shell
5. the active or next sprint breaks work into reviewable execution slices
6. the active or next sprint makes acceptance and verification explicit for
   those slices instead of leaving success implied
7. contract, schema, API, package-layout, plugin architecture,
   runtime-boundary, host/gateway, or import-boundary work names project
   evolution mode and requires an impact inventory before sprint start
8. later candidates remain provisional unless they are explicitly prepared
9. the prepared sprint names concrete validation expectations and handoff
   guidance
10. the sprint pack is rich enough to survive a session reset without relying on
   chat history

## Sprint Initialization

Do not start sprint execution until:

1. the roadmap exists
2. `roadmap_ready` is `pass`
3. the active or next sprint folder is initialized
4. `sprint_content_ready` is `pass` for the active or next sprint
5. the prepared sprint has a standalone `sprint.md`
6. the prepared sprint has a `decision-log.md`
7. the prepared sprint includes a concrete validation plan
8. when needed, `sprint_start_ready` is explicit after context refresh
9. a final audit candidate is visible in the roadmap
10. the workflow stops after initialization and waits for an explicit user
   request before the active sprint checkpoint begins

## Sprint Start Readiness

`sprint_start_ready` is `pass` only when:

1. the active or next sprint is execution-ready
2. the smallest required resume file set has been read after any session reset
3. blockers or pending handoff markers have been resolved or explicitly carried
   forward
4. the next action is explicit before implementation begins
5. the execution slices are reviewable enough that another operator could pick
   a slice and start work without re-planning the sprint
6. triggered Project Evolution Gate work has an impact inventory of every
   repo-owned affected implementation before implementation begins
7. the sprint `decision-log.md` exists and is ready to absorb running
   decisions as execution proceeds
8. the active interaction mode is explicit and does not conflict with the
   current initiative status artifacts
9. in `reviewed` mode, the pre-sprint preview is written down and explicitly
   states that the sprint has not started yet
10. in `reviewed` mode, non-trivial sprint previews preserve the richer
   counterfactual structure:
   `What Repo Truth Says`, `Inference`, `Implementation Paths`,
   `Recommendation`, then the questions that change the sprint path
11. in `reviewed` mode, any questions that change the sprint path are resolved,
   and the later explicit human approval starts the sprint directly while being
   recorded as `sprint_start_ready: pass` when that gate is used

## Archive Readiness

`archive_ready` is `pass` only when:

1. `initiative_complete` is effectively satisfied pending explicit human review
2. the final audit output is ready for review
3. `retained-note.md`, `README.md`, and `roadmap.md` reflect the final state
4. archive is being considered explicitly rather than as an automatic side
   effect

## Sprint Closeout

`sprint_closeout` is `pass` only when:

1. planned in-scope work is complete or explicitly blocked
2. known in-scope defects are documented
3. validation results are recorded
4. relevant documentation and synchronized artifacts are updated or explicitly marked unchanged
5. triggered Project Evolution Gate inventory items are converted, removed, or
   explicitly operator-deferred
6. compatibility-preserving paths have a reviewed reason, removal path when
   temporary, and tests proving both old and new behavior
7. evidence pointers exist when evidence was generated, with
   `evidence/index.md` as the first-stop evidence router when present
8. touched workflow documents satisfy ub-quality formatting and structure rules
9. the active sprint `decision-log.md` reflects the material sprint decisions,
   reversals, or deferrals
10. `rollup.md` is updated only when the sprint materially affected
   cross-sprint understanding; otherwise it may remain unchanged
11. the next sprint can resume from `closeout.md`, `decision-log.md`,
   `evidence/index.md` when present, and the compact current-position route in
   `roadmap.md`
12. the workflow's next-step behavior matches the active interaction mode
13. when the active interaction mode surfaces user-facing post-execution
    reporting, considerations moving forward and things to watch are explicit
14. when the active interaction mode surfaces post-execution reporting, a
    recoverable post-execution summary is recorded in `closeout.md`
15. in `reviewed` mode, the post-execution report itself is the pause boundary
    before any later move-on request opens the next pre-sprint preview

## Initiative Completion

`initiative_complete` is `pass` only when:

1. all implementation sprints have closeout records
2. the final audit ran as the last roadmap item
3. initiative-level validation is recorded and traceable
4. relevant documentation and synchronized artifacts reflect the shipped behavior
5. follow-up audit or refactor decisions were captured
6. `retained-note.md` was written
7. `rollup.md`, `README.md`, and `roadmap.md` reflect the final state when
   their owned facts changed
8. touched workflow documents satisfy ub-quality formatting and structure rules
9. the final audit output is ready for human review before any archive action
10. the recorded interaction mode history does not contradict the final
    initiative state

## Review Questions

When validating an initiative or sprint, ask:

1. could another developer, PM, or agent resume this without prior chat
   history?
2. is the next action explicit?
3. is the current blocker or gate state explicit?
4. was the scale decision intentional: direct bounded task, lightweight spec,
   or initiative?
5. if lane promotion happened, is the reason for that promotion explicit?
6. are validation expectations concrete instead of implied?
7. are documentation and synchronized artifacts accounted for instead of assumed?
8. do the touched workflow documents satisfy ub-quality formatting and structure rules?
9. is the final audit still present as the terminal roadmap step?
