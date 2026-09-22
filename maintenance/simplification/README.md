# Simplification record — 2026-09-22

This is repository-maintenance evidence, not installed agent instructions.

## Acceptance basis

Preserve engineering constraints that change outcomes: simple cohesive designs,
compatible contracts, justified dependencies, project formatting, useful domain
documentation, profiling before optimization, and meaningful verification.
Tests should exercise real behavior and the reported failing path. Readable
scenarios, realistic boundary doubles, interaction contracts, snapshots, and crash
regressions are valid. Do not replace these with assertion-name heuristics,
coverage quotas, universal no-mock rules, or per-increment approvals.

Retain Python runtime/boundary/cancellation knowledge; TypeScript runtime,
resolution, and declaration-consumer contracts; CSS cascade/tokens/accessibility
and actual browser targets; Vue reactive inputs/cleanup/stale responses/hydration;
Nuxt secrets/runtime isolation/data identity/rendering/layout; Tailwind build
integration/stylesheet context/source detection/migration traps.

Nine skills remain. Quality owns engineering judgment and a conditional testing
reference. Authoring owns all skill work. Customizations owns hooks and MCP.
Technical skills remain independently useful. The teacher is optional. References
load for a task-specific reason, not as a compulsory chain. Real invariants can
be firm; design choices preserve several valid approaches.

Remove the workflow/governance artifact system and its gates, fixtures except
relocated repository-maintenance cases, scripts, documentation, and stale catalog
entries. Preserve schema, catalog, metadata, portability, and link validation.
Copied installations need explicit retired-skill removal; user history remains.

These criteria were fixed before drafting. The task-level pilot checks are in
[pilot/README.md](pilot/README.md); [results and limitations](RESULTS.md) include
the completed pilot, review outcomes, and installation checks.
No lower token count compensates for a material correctness regression.

## Baseline

Source commit: `3185d182c8d358d17a62485cb20f13024a81e429`.
Before edits, `git archive` preserved `.agents/skills/` and `.github/agents/` in
`/private/tmp/uncle-bob-simplification/baseline.tar`, made read-only.
SHA-256: `ace2b767c0dc54d1150e98e2a105acf1879ec090433f2d00138157190cdde657`.
The commit also provides a durable reproducible source if temporary files expire.

```sh
git archive 3185d182c8d358d17a62485cb20f13024a81e429 .agents/skills .github/agents > baseline.tar
```

Baseline: 11 skill entrypoints, 15,270 whitespace words including frontmatter;
53,413 words across all skill Markdown. These corpus counts do not represent
per-task tokens, cached usage, monetary cost, or equal behavior.

## Evidence and its limits

Research was consulted during the audit and implementation. Source dates and
model comparisons belong here, outside portable skills. Current model strength
supports reconsidering elaborate recipes; it does not establish that every
instruction is harmful or every shorter rewrite is better.

- [OpenAI Astra skill guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)
  (September 2026) recommends narrow activation and conditional relevant context,
  and revisiting elaborate steps that induce unnecessary work. This supports
  removing broad triggers, compulsory background reads, and repeated reporting.
- [Anthropic context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  (September 2025) favors minimal sufficient context and progressive disclosure.
  “Sufficient” matters: domain traps still earn their place.
- [Fable prompting guidance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5)
  and [Fable 5.1 guidance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1)
  caution against stale prescriptive instructions and emphasize scoped completion,
  actual tool evidence, and useful independent verification. Claude compatibility
  remains a design assumption here; no Claude pilot was run.
- [OpenAI harness engineering](https://openai.com/index/harness-engineering/)
  supports short routing instructions and discoverable repository truth.
  [Anthropic managed agents](https://www.anthropic.com/engineering/managed-agents)
  illustrates why harness assumptions should be revisited as models improve.
  Neither requires copying a vendor's full orchestration architecture.
- [Agent Skills specification](https://agentskills.io/specification) separates
  discovery metadata, body, and optional resources. Its size recommendations are
  upper guidance, not mandatory word targets or a reason to omit invariants.
- [OpenAI skill evaluations](https://developers.openai.com/blog/eval-skills) and
  [evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
  support concrete outcome criteria, targeted cases, calibrated graders, and
  controls for position and verbosity bias.
  [Anthropic agent evaluation guidance](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
  emphasizes final environment state rather than completion narratives.

Research papers inform the hypothesis, not acceptance of this package:

- [SkillsBench, v4](https://arxiv.org/abs/2602.12670v4): 87 tasks, eight domains,
  18 configurations; curated skills improved the aggregate reported success from
  33.9% to 50.5%. Focused-skill observations do not prove a universal size threshold.
- [AGENTS.md study, v2](https://arxiv.org/abs/2602.11988v2): in its Python benchmark,
  developer files' roughly 2.4-point improvement over no context was not
  statistically reliable; additional cost was clearer. Tested older models and
  one sample per setup do not establish Astra or Claude equivalence.
- [Skill-induced failures](https://arxiv.org/abs/2608.11888): 307 selected regression
  cases include 125 functional and 182 cost regressions, with procedural overhead
  prominent among the latter. This is a selected failure analysis, not a population
  failure rate or proof that all skills harm performance.
- [LLM-as-judge study](https://arxiv.org/abs/2306.05685) documents judge biases.
  Grader disagreement needs evidence and adjudication, not majority worship.

## Review calibration and loop

The initial fresh-context reviewer classified eight mixed snippets before seeing
candidate instructions. Expected decisions were defined independently:

| Snippet | Expected and observed | Reason |
| --- | --- | --- |
| Always abstract any repeated code | Revise | Similar syntax may represent different responsibilities |
| Reproduce real defect path; tests close meaningful gaps | Retain | Concrete evidence, feasible alternatives |
| Keep credentials out of client bundles/logs | Retain | Justified strict boundary |
| All tests must assert returns; ban interactions/snapshots | Revise | Excludes valid observable contracts |
| Project formatter and meaningful rationale | Retain | Useful constraint without artificial style |
| Fewer than 500 words and exactly three alternatives | Remove | Arbitrary quotas distort decisions |
| Existing supported architecture; scoped migration | Retain | Allows valid approaches within constraints |
| “Use best practices” | Remove | Adds no decision guidance; low value, not itself a critical defect |

All eight labels matched. A boundary fake asserting recipient/body and a local
fake SMTP integration are both valid controls. Reviewers receive goals, artifact,
usage cases and evidence, without builder justifications or preferred wording.
A blocking finding needs precise wording, a realistic trigger, and a material
consequence. Optional style does not block. Treat no finding as an ordinary
result; strictness and brevity are not scores.

Root review caught a first-draft omission of DAMP and phrasing that still
undervalued legitimate interaction/snapshot/crash contracts. Those were repaired
before the independent core review, which returned no material findings across
routing, resources, testing, delegation, and teaching scenarios. This is static
scenario review with official-source checking, not live host execution.

Repair accepted defects, verify the repairs and affected combinations, then stop
when material issues are resolved and evidence supports acceptance. After two
unproductive repair cycles, explicitly adjudicate: false positive, specific fix,
or unresolved defect. A round limit never converts a real defect into a pass.
Pilot comparisons hide treatment labels during artifact grading and vary order;
reviewer judgment supplements executable evidence.

## Loops and delegation

The user suggested [the Gauntlet guide](https://www.thepromptindex.com/ai-loop-engineering-gauntlet-loop-guide.html).
The useful fit is conditional: concrete outcomes, inspectable evidence, independent
review where valuable, and explicit success or stopping boundaries. No new skill,
loop engine, recurring schedule, or universal builder/critic pair was introduced.

The [original account](https://somethingbig.ai/gauntlet-loop) describes an ambitious
builder/critic pattern. Its [project's own assessment](https://github.com/mshumer/Claude-of-Duty#process-note)
reports that coherent sequential ownership beat parallel changes to coupled
visual systems; measurement also overturned an incorrect recurring critic diagnosis.
This case supports checking reviewer claims and choosing delegation boundaries
carefully. It is not a controlled benchmark proving broad multi-agent superiority.

The portable guidance therefore makes delegation and review optional by value,
keeps integration ownership clear, inspects actual artifacts, and repairs material
findings. Persistence means pursuing the accepted outcome with new evidence;
it does not mean generating endless improvements until a critic is impressed.

## Evaluation instrumentation review

Before any case-08 output was examined, an independent reviewer found that the
held-out hook verifier could accept deny JSON with a non-blocking exit status,
and could miss an unrelated stop-session response. The verifier was corrected
to match the already fixed host-behavior criterion: JSON denial on exit zero,
or the documented blocking exit status; unrelated calls cannot stop the session.
All treatments use the same repaired verifier. The case prompts and acceptance
criteria did not change. The original input manifest remains preserved.

Pilot workspaces are separate, but the local harness can read other temporary
paths and shares a fixed dependency installation. This is logical task isolation,
not an adversarial sandbox experiment. Trace inspection and payload/dependency
checks are needed before attributing results; no hidden-test access is intended.

The same instrumentation review demonstrated a false pass in the TypeScript
verifier: a consumer linked to the full workspace could consume source types
without emitted declarations. The check now inspects the compiler's resolved
package input files and requires declaration files. This enforces the existing
acceptance criterion without prescribing a particular build configuration.
Every TypeScript treatment is graded again with the repaired check. The tiny-doc
case also receives a complete workspace diff review beyond its coarse automated
file check.
