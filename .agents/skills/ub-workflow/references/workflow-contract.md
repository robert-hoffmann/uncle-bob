# Workflow Contract

Use this contract for initiatives that need planning, decomposition, stop-resume
safety, and a durable completion record.

## Intake Classification

Start rough work by choosing the smallest lane that can still hold the needed
decisions and validation.

1. direct bounded task: use when the work is a truly small fix or bounded task
   with straightforward execution and no need for a durable planning artifact
2. lightweight spec: use when the work is still bounded, but now needs
   assumptions, scope, options, validation, or an execution shape written down
   without justifying a roadmap and sprint pack
3. initiative: use when the work is multi-session, risky, cross-cutting,
   staged, or likely to benefit from a PRD, roadmap, and resumable sprint
   execution model

The lifecycle below applies to initiative work. Lightweight specs are a
bounded alternative path, not a weakened initiative lane.

## Lane Promotion Heuristics

Use these heuristics to keep direct bounded work narrow without making lane
selection mechanical.

Stay in direct bounded work when:

1. the task is a truly small bounded fix
2. execution is straightforward enough that a durable artifact would add more
   ceremony than clarity
3. another operator could still execute the work safely from the live context
   without reconstructing assumptions, options, or validation

Promote to a lightweight spec when:

1. brainstorming has become real planning, even before implementation starts
2. the work now needs explicit goals, non-goals, assumptions, alternatives, or
   validation written down
3. the agent is forming a concrete execution plan that should survive chat
   loss, handoff, or pause
4. the work has multiple moving parts but still does not need roadmap-driven
   sequencing or sprint preparation

Common triggers:

1. planning-heavy conversation
2. multiple meaningful options
3. likely cross-file or cross-surface coordination
4. explicit execution plan formation
5. repeated clarifications that are shaping the contract of the work
6. likely multi-session continuation

Promote to an initiative when:

1. the work now needs PRD-level decomposition
2. sequencing or dependencies matter enough to need a roadmap
3. execution likely spans sessions or contributors
4. the change is clearly cross-cutting enough that sprint preparation would
   reduce risk

Bias:

1. prefer a lightweight spec over an initiative for medium planning work
2. escalate to an initiative earlier once staged execution is clearly emerging

Promotion visibility:

1. keep lane choice lightweight for true small direct work
2. when promoting from direct bounded work to a lightweight spec or from a
   lightweight spec to an initiative, surface a short promotion note
3. that note should name the new lane, explain why the prior lane is no longer
   the smallest safe surface, and explain why the chosen lane is sufficient
   without over-escalating

## Project Evolution Gate

Project evolution mode defaults to `forward-only` unless the host repository
records a reviewed compatibility-preserving decision.

In forward-only mode:

1. contract, schema, API, package-layout, runtime-boundary, host/gateway,
   import-boundary, plugin architecture, or architecture work must inventory
   every repo-owned impacted implementation before sprint start
2. closeout is blocked until each impacted item is converted, removed, or
   explicitly operator-deferred
3. shims, fallback loaders, transitional allowlists, and legacy preservation
   paths are not valid completion evidence
4. wording such as `where practical`, `selected packages`, `in scope`,
   `transitional`, or `preserve fallback` must be paired with a concrete
   inventory item and explicit operator deferral
5. `minimal safe work` must not mean sample-proof-only work when current
   implementations already exist under the same contract

Compatibility-preserving mode requires a reviewed reason, a removal path when
the compatibility path is temporary, and tests proving both old and new
behavior.

## Lifecycle

Execute work through these phases:

1. research and discovery
2. PRD authoring and readiness
3. initiative scaffold and baseline setup
4. roadmap candidate-queue shaping and approval
5. active or next sprint-content preparation
6. active or next sprint materialization and start readiness
7. ordered sprint execution
8. sprint closeout and review pause
9. final audit and review pause
10. retained note and archive decision

## Initiative-Level Gates

Use these workflow gates:

| Gate                   | Meaning                                                         | Allowed States            | Ownership                     |
| ---------------------- | --------------------------------------------------------------- | ------------------------- | ----------------------------- |
| `research_ready`       | Discovery is grounded enough to support a durable PRD           | `pass`, `fail`, `blocked` | shared workflow gate          |
| `prd_ready`            | The PRD is execution-ready and roadmap work can start           | `pass`, `fail`, `blocked` | shared workflow gate          |
| `roadmap_ready`        | The compact candidate queue is approved for next-step preparation | `pass`, `fail`, `blocked` | human-owned review checkpoint |
| `sprint_content_ready` | The sprint pack has execution-ready sprint PRDs                 | `pass`, `fail`, `blocked` | shared workflow gate          |
| `sprint_start_ready`   | The next sprint can begin after context refresh when needed     | `pass`, `fail`, `blocked` | optional shared start gate    |
| `sprint_closeout`      | The active sprint is safe to pause, hand off, or close          | `pass`, `fail`, `blocked` | shared workflow gate          |
| `archive_ready`        | Final audit output is ready for explicit archive review         | `pass`, `fail`, `blocked` | human-owned review checkpoint |
| `initiative_complete`  | The initiative has completed final audit and retained note      | `pass`, `fail`, `blocked` | shared terminal workflow gate |

State intent:

- `pass`: required workflow controls are satisfied
- `fail`: the work was evaluated and one or more controls failed
- `blocked`: the workflow cannot progress yet because prerequisites are missing

Ownership intent:

- `human-owned review checkpoint`: requires explicit user approval or review
   before the workflow advances
- `shared workflow gate`: can be evaluated by the operator or agent, but the
   rationale must be written down in initiative artifacts
- `optional shared start gate`: use when a fresh or resumed sprint needs an
   explicit start-readiness confirmation before execution begins

## Interaction Modes

Interaction mode is a workflow-behavior layer, not a readiness layer.

Lane decides which artifacts and readiness checks are required.
Mode decides how execution is surfaced to the user once that lane is actually
ready.

Mode precedence:

1. explicit user turn override
2. persisted artifact mode
3. default fallback = `reviewed`

Persistence:

1. initiative lane: persist mode in initiative artifacts
2. lightweight-spec lane: persist mode in `spec.md`
3. direct bounded lane: runtime only unless the work is promoted into a
   durable artifact

Canonical modes:

1. `reviewed`
   - user-facing pre-sprint preview as a distinct sprint-start checkpoint
   - the preview evaluates what the sprint would do if it started now, before
     any implementation begins
   - non-trivial sprints should surface multiple implementation paths with
     concise pros and cons plus a recommended path
   - questions that change the sprint path should be resolved before execution
     using the structured question fallback when needed
   - explicit human approval before execution; when `sprint_start_ready` is
     used, that gate records the same approval rather than adding another
     prompt
   - user-facing post-execution reporting
   - the post-execution report is the pause boundary between sprints or
     bounded execution chunks
   - a later move-on request opens the next pre-sprint preview and start
     approval prompt
2. `flow`
   - short user-facing pre-execution note
   - richer user-facing post-execution reporting
   - no pre-execution pause, but manual advancement after each sprint or
     bounded execution chunk
3. `auto`
   - internal pre-execution analysis by default
   - concise user-facing post-execution reporting
   - automatic advancement unless interruption conditions are met
4. `continuous`
   - user-facing alias: `yolo`
   - internal analysis and artifact updates still required
   - no routine user-facing pre/post-execution reporting
   - no routine pause between sprints or bounded execution chunks
   - interrupt only when a major blocker or conflict requires aborting or
     pausing the work

Question handling:

1. for multiple-choice user prompts, follow the shared choice-question
   contract in `../ub-authoring/references/authoring-conventions.md`
2. when text questions are used for a reviewed-mode pre-sprint preview, keep
   the same decision structure as the canonical reviewed-mode pre-sprint
   preview pattern below.
3. In `reviewed` mode, resolve the questions that change the sprint path
   before the explicit start-approval question.
   A request like `Start the next sprint.` opens the preview, but it does not
   count as sprint-start approval in the same turn.
   A later affirmative approval after that preview starts execution directly
   and records `sprint_start_ready: pass` when the gate is used.

Mode reporting:

1. user-facing execution contexts should include a concise mode reference so
   the user does not need to search the docs for the mode names
2. in `reviewed` mode, the pre-sprint preview should explicitly say the sprint
   has not started yet and should explain what the sprint would do if it
   started now
3. for non-trivial reviewed-mode sprints, that preview should surface at least
   two plausible implementation paths with concise pros and cons plus a
   recommended path
4. in `reviewed` mode, the preview should make the active sprint, chosen path,
   approval boundary, and any questions that change the sprint path explicit
   before execution begins
5. for non-trivial reviewed-mode sprints, lead the user-facing preview with
   the actual sprint analysis rather than artifact-update or validation
   bookkeeping; artifact sync notes are secondary and should not be the opener
6. user-facing post-execution reporting should cover what changed, why it
   mattered, considerations moving forward, assumptions made, and things to
   watch whenever the active mode surfaces post-execution reporting
7. in `reviewed` mode, the post-sprint report is the pause; the next user
   move-on request opens pre-sprint analysis for the next sprint and asks for
   approval to start it

## Reviewed-Mode Pre-Sprint Preview Pattern

This is the canonical reviewed-mode sprint-start pattern.
Other workflow surfaces should summarize it, not redefine it.

Always required:

1. state that the sprint is still in pre-sprint mode
2. state that no implementation has started yet
3. explain what the sprint would do if it started now
4. name the intended or recommended path
5. state the approval boundary explicitly
6. state that execution begins only after a later approval message, not from
   the same start request that opened the preview
7. state that the later approval starts the sprint directly and is not followed
   by a second start prompt

Required only for non-trivial reviewed-mode sprints:

1. lead with the actual sprint analysis, not artifact-update or validation
   bookkeeping
2. include a `What Repo Truth Says` section that captures the current repo
   facts that materially shape the sprint
3. include an `Inference` section that explains what those facts mean for the
   sprint now
4. include an `Implementation Paths` section with at least two plausible paths
5. include concise pros and cons for each path
6. mark the recommended path with `(*)`
7. include a `Recommendation` section that explains why the recommended path
   is currently the best fit
8. ask the questions that change the sprint path before asking for the single
   explicit sprint-start approval
9. close with the explicit approval boundary and a no-edits-yet statement

Treat a sprint as non-trivial when any of these are true:

1. more than one plausible path would materially change scope, ordering,
   touched surfaces, or later sprints
2. the sprint touches shared contracts, governance boundaries, or other
   cross-cutting behavior
3. the user could reasonably want to steer the path before execution starts

Compact example:

```text
Sprint 03 is still in pre-sprint mode only.
No implementation has started.

If we started this sprint now, the job would be to tighten governance-owned
guidance around the minimum durable record without changing the governance
model.

What Repo Truth Says

- The governance model is already coherent enough for normal initiative work.
- The remaining friction is that “minimum durable record” is still slower to
  infer than it should be.
- The repo does not need a new governance system; it needs faster operator
  guidance.

Inference

This sprint should stay narrow and calibrate governance-owned guidance rather
than widen into command-policy cleanup or catalog-wide consistency work.

Implementation Paths

`A` (*) narrow owner-surface calibration
(Best fit because it solves the fast-path problem directly without widening
scope.)
`B` broader governance-surface harmonization
(Pros: more complete in one pass. Cons: blends into later consistency work.)
`Custom`

Recommendation

`A` is the strongest fit because it improves the operator fast path without
quietly redesigning governance.

Questions That Change The Sprint Path

Which path should this sprint use before it starts?

Start approval:
I have not started Sprint 03.
This preview turn does not start execution.
Execution would begin only after a later approval message that approves
path `A`. That approval would start the sprint directly; there will not be a
second start prompt.

No files were edited in this pre-sprint evaluation step.
```

## Execution Rules

1. Finish or explicitly defer the discovery needed to make the PRD
   self-contained before advancing `prd_ready: pass`.
2. Make the scale decision explicit before opening initiative artifacts:
   direct bounded task, lightweight spec, or initiative.
3. Keep direct bounded work narrow; do not stay direct once the conversation
   becomes planning-heavy, medium-sized, execution-shaped, or clearly useful
   enough that another operator would benefit from a durable mini-contract.
4. Do not route rough ideas into a full initiative when a direct bounded task
   or lightweight spec is sufficient.
5. Use a lightweight spec under `./.ub-workflows/specs/YYYY-MM-DD-slug/spec.md`
   when the work is still bounded but now needs assumptions, scope, options,
   validation, or an execution plan written down.
6. Planning-heavy brainstorming is enough to justify a lightweight spec when it
   has become real execution shaping rather than casual chat.
7. Prefer a lightweight spec over an initiative for medium planning work, but
   escalate to an initiative as soon as the work clearly needs PRD-level
   decomposition, roadmap sequencing, or staged execution.
8. When lane promotion happens, surface a short promotion note that explains
   why the prior lane is no longer the smallest safe surface.
9. Treat `roadmap.md` as the compact current-position and candidate-queue
   capsule.
10. Shape the roadmap around current truth, candidate order, dependency
    posture, and active or next sprint routing.
11. Surface the roadmap review checklist and wait for explicit human approval
    before setting `roadmap_ready: pass`.
12. Do not prepare future sprint content, initialize sprint folders, or begin
    sprint execution until `roadmap_ready: pass`.
13. Prepare only the active or next sprint as a standalone execution-ready
    `sprint.md` before that sprint begins.
14. During sprint preparation, expand roadmap subtasks into richer execution
    slices in the sprint plan rather than leaving the sprint as a flat checklist.
15. Use named pending handoff markers only in sprint fields that legitimately
    depend on prior closeout truth.
16. Materialize or repair sprint folders only for the active or next sprint by
    default, preserving prepared sprint content. Bulk materialization is an
    explicit operator choice, not the default.
17. When a fresh or resumed sprint needs additional context refresh, record that
   checkpoint explicitly before advancing `sprint_start_ready: pass`.
18. In `reviewed` mode, surface a distinct pre-sprint preview checkpoint before
    execution begins.
19. That preview must make explicit that no implementation has started yet,
    explain what the sprint would do if started now, surface alternatives when
    the sprint is non-trivial, and ask any questions that change the sprint
    path needed to calibrate the sprint path.
20. For non-trivial reviewed-mode sprints, that preview should lead with the
    sprint analysis itself:
    `What Repo Truth Says`, `Inference`, `Implementation Paths`,
    `Recommendation`, then the questions that change the sprint path.
    Do not lead the user-facing preview with artifact-update or validation
    bookkeeping.
21. Wait for explicit human approval only after the reviewed-mode preview and
    its questions are resolved, then start the sprint and record
    `sprint_start_ready: pass` when that gate is used.
22. In `reviewed` mode, that approval must come in a later user reply after
    the preview is shown.
    Do not infer sprint-start approval from the same user turn that requested
    the sprint start.
    Do not ask a second start question after that later approval.
23. Stop after sprint-pack preparation and wait for an explicit user request
    before Sprint 01 or any later sprint begins.
24. Keep sprint execution ordered unless the roadmap explicitly allows parallel
    work.
25. Resolve and honor the active interaction mode before execution begins.
26. For initiative sprint execution, every mode requires the same readiness
    prerequisites: approved roadmap, prepared active or next sprint pack,
    execution-ready current sprint, and no unresolved blockers preventing safe
    execution.
27. Use each sprint's `decision-log.md` as the running sprint-level memory
    surface and use `rollup.md` as the compact cross-sprint durable-summary
    capsule.
28. Keep `research/` supportive and cross-sprint in character, and keep
    `exceptions/` bounded and explicit instead of treating either folder as a
    generic note dump.
29. Update broader artifacts only when their owned facts change: `roadmap.md`
    for current position or candidate routing, `README.md` for phase/blocker
    resume state, and `rollup.md` for cross-sprint durable truth.
30. For triggered forward-only work, keep the impact inventory current in the
    sprint plan or decision log, and do not close until every item is
    converted, removed, or explicitly operator-deferred.
31. Keep the active sprint's `decision-log.md`, `closeout.md`, and evidence
    current before pausing.
32. When the active mode surfaces post-execution reporting, write a recoverable
    post-execution summary into `closeout.md` before the workflow pauses or
    advances.
    In `reviewed` mode, treat that report itself as the pause boundary.
33. Materialize newly introduced additive workflow files in existing sprint
    folders from the canonical `ub-workflow` sprint template when it evolves,
    without overwriting prepared sprint content.
34. `reviewed` and `flow` stop after every sprint closeout so the human can
    review before the next sprint begins.
35. `auto` may continue after sprint closeout unless a hard blocker, material
    ambiguity, repo-truth conflict, or later-sprint-shaping decision requires
    interruption.
36. `continuous` / `yolo` may continue without routine user-facing reporting,
    but must abort or pause when a major blocker or conflict requires explicit
    user resolution, and that interruption must be documented clearly.
37. Keep a final audit candidate visible in the roadmap, then stop for
    explicit review before `archive_ready: pass` or any archive action.
38. Treat the number of implementation sprints as evidence-driven; later
    candidates stay provisional until refreshed from current truth.

## Operations Root Bootstrap

For this repository, the deterministic helper owns operations-root bootstrap.

Rules:

1. If `./.ub-workflows/` is missing, `create` bootstraps it before creating the initiative.
2. The generated operations root does not require a copied local `initiative-template/` directory.
3. The helper must keep the operations-root `README.md` synchronized after create and archive actions.

## Recovery Rules

When the initiative state is partial or inconsistent, prefer the smallest corrective step:

1. rough idea without a clear lane: make the scale decision before opening PRD
   or roadmap work
2. missing `./.ub-workflows/`: run the deterministic create flow and bootstrap
   it
3. initiative exists without a copied or refined `./prd.md`: import or
   complete the PRD before planning continues
4. initiative exists without an approved roadmap capsule: complete
   `roadmap.md` before preparing sprint content or initializing the next sprint
5. roadmap exists but is not yet approved: keep sprint preparation and sprint
   initialization blocked and finish roadmap review first
6. roadmap exists without prepared active or next sprint content: prepare that
   sprint pack before execution continues
7. sprint folders exist but the active or next `sprint.md` is still a
   placeholder shell: block execution and complete that sprint preparation first
8. later sprint start depends on prior closeout truth: read the prior
   `closeout.md` and replace any named pending handoff markers that are now
   resolvable
9. initiative or sprint memory surfaces are missing after template evolution:
   backfill `rollup.md` or sprint `decision-log.md` from the canonical
   templates before continuing
10. archive requested before completion: block the archive and explain the
   missing controls

## Resume Order

When resuming inside one initiative root, read in this order:

1. `./README.md` for phase, gate, blockers, and next action
2. `./roadmap.md` for current position and active or next sprint routing
3. `./rollup.md` only when cross-sprint durable truth is needed
4. the most relevant prior sprint `closeout.md` when one exists
5. the active or next sprint `sprint.md`
6. the active sprint `decision-log.md` when one exists and the sprint is in
   progress
7. `./prd.md` only if initiative-level context is still missing

When resuming a lightweight spec root, read `./spec.md` first.

## Stop-Resume Discipline

Before stopping work, ensure:

1. `README.md` reflects the current phase and next action when those fields
   changed
2. `roadmap.md` reflects current position and active or next sprint routing
   when those fields changed
3. the active or next sprint has an execution-ready `sprint.md` before any
   sprint start, or the active sprint has an up-to-date `closeout.md` when
   execution has already begun
4. `rollup.md` reflects cross-sprint decisions, validation, or deferrals only
   when they materially affect later work
5. the active sprint's `decision-log.md` is current enough to explain the
   running state
6. any generated evidence is stored with the active sprint
7. blockers are written down explicitly
8. the human review checkpoint is explicit whenever sprint-pack preparation,
   sprint closeout, or final audit just completed

## Final Audit Minimum

The final audit must confirm at minimum:

1. roadmap scope was actually executed
2. no material work was silently skipped
3. triggered Project Evolution Gate inventories were closed or explicitly
   operator-deferred
4. synchronized docs, tests, and related artifacts are current where applicable
5. required validation has been run or explicitly deferred
6. the user was asked about follow-up audits or refactors
7. the retained note reflects the final state
8. `rollup.md` reflects the final cross-sprint summary
9. archive readiness was surfaced explicitly for human review before any
   archive action
