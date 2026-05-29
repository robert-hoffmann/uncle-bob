---
artifact_id          : REPLACE_SPRINT_ARTIFACT_ID
artifact_type        : sprint_plan
status               : draft
context_tier         : T3
updated_at           : REPLACE_UPDATED_AT
summary_budget_lines : 480
---

# Sprint: REPLACE_SPRINT_TITLE

## Objective

REPLACE_SPRINT_OBJECTIVE

## Source

- Accepted discovery or reviewed preview: REPLACE_SPRINT_SOURCE

## Why Preview Instead Of Discovery

- Routing trigger: Replace with why discovery is not required, or promote this
  candidate to discovery before implementation.
- Discovery trigger check: Replace with route-changing uncertainties, or
  `none`.
- Promotion rule: If preview work finds sequence, scope, appetite, product
  direction, contract, runtime-boundary, or path-selection uncertainty, stop
  and create discovery before start.

## Product Increment Contribution

- Contribution type: Replace with `direct`, `enabling`, or `audit`.
- Visible increment unblocked: Replace with the product increment this sprint ships or unblocks.
- Why not direct: Replace with reason if enabling or audit, otherwise `n/a`.
- Enabling-chain check: Replace with whether this is the second consecutive enabling or prerequisite sprint.

## Bet Framing

- Appetite: REPLACE_APPETITE
- Success evidence: REPLACE_SUCCESS_EVIDENCE
- Circuit breaker: REPLACE_CIRCUIT_BREAKER
- Non-goals: REPLACE_NON_GOALS
- Deferral path: REPLACE_DEFERRAL_PATH

## Scope

1. Replace with exact scope.

## Scope Completion Rule

When this sprint uses words like `smallest`, `narrow`, or `only as needed`,
they mean the smallest objective-complete vertical slice. Every named owned
surface, required evidence gate, and exit criterion remains in scope unless
the operator explicitly changes the objective.

## Execution Slices

1. Replace with slice objective, acceptance, verification, dependencies, and likely touched areas.

## Validation Plan

1. Replace with concrete validation commands or checks.

## Live Validation Matrix

| Gate | Status | Command | Credentials / env | Evidence path | Pass criteria | Redaction |
| --- | --- | --- | --- | --- | --- | --- |
| `provider_live_smoke` | out of scope | `n/a` | `n/a` | `n/a` | Not touched by this sprint. | No raw prompts, responses, secrets, or raw tool arguments. |
| `external_agent_live_probe` | out of scope | `n/a` | `n/a` | `n/a` | Not touched by this sprint. | No credentials, transcripts, prompts, or raw command arguments. |

## User Or Operator Evidence

- Status: Replace with `used`, `not triggered`, or `deferred`.
- Evidence: Replace with user/operator input, operator decision, or `n/a`.
- Decision impact: Replace with how the evidence changes the sprint path, or why it does not.

## Reviewed-Mode Start Checkpoint

This sprint has not started yet. In reviewed mode, preview the path and wait
for later explicit approval before implementation.

## Context Receipt

Replace with loaded artifacts, skipped surfaces, source-pack fanout, and budget exceptions.

## Exit Criteria

1. Every accepted objective claim has fresh named passing proof.
2. Required validation and live gates pass after the final relevant change.
3. Evidence is routed through `evidence/index.md`, with required objective
   gates separated from optional, not-triggered, blocked, out-of-scope, or
   operator-deferred checks.
4. Required objective proof is not deferred while closing the original
   objective as passed.
5. Decision log and closeout are current, including the closeout outcome and
   learning review.
