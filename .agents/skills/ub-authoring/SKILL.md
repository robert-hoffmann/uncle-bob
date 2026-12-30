---
name: ub-authoring
description: Create, improve, review, or remove portable skills and their descriptions, references, scripts, and assets. Use for skill routing, instruction design, packaging, and validation; use ub-customizations for hook or MCP configuration.
---

# UB Authoring

Own the complete skill lifecycle. Inspect the task, target host, existing
artifacts, and immediate consumers before changing the skill's purpose or
interfaces. Ask only about unresolved choices that materially affect the result.

## Content and routing

- Describe the user intent that activates the skill. Add exclusions when an
  adjacent skill is likely to activate incorrectly; do not list every unrelated
  task. A description edit usually needs no deeper reference.
- Keep non-obvious constraints, domain knowledge, and reliable procedures that
  improve the task. Remove repeated host instructions, generic knowledge, and
  requirements already enforced by project tooling. Shorter is useful only
  while the skill preserves its essential behavior.
- Put constraints needed on every invocation in the body. Move conditional
  detail to a focused reference with a specific read condition. Do not make
  those references compulsory background reading or build nested read chains.
- Use a short example when it resolves ambiguity. Do not force identical
  sections, interviews, answer schemas, or project documents across skills.
- Separate portable instructions from host-specific behavior. Keep resources
  inside the skill and use relative paths. Declare real runtime or sibling
  dependencies; do not rely on the authoring repository's docs, CI, or scripts.

## Packaging and validation

A skill needs a directory containing `SKILL.md` with YAML `name` and
`description`. Match the name to its directory. Check the
[Agent Skills specification](https://agentskills.io/specification) when changing
format or compatibility details; verify host extensions against that host's
current documentation rather than treating them as portable fields.

When adding or changing executable helpers or output assets, read
[Scripts and assets](references/resources.md). Pure wording changes do not need
that reference. For hooks or MCP configuration, use `ub-customizations` only
when the request includes that additional artifact; using an existing tool does
not require integration guidance.

Check local links, packaging, and affected consumers. When moving or removing
a skill, update dependent references and the target project's catalogues or
docs in the same change. Do not leave an empty compatibility skill by default.

Evaluate representative in-scope, adjacent, and boundary requests when changing
routing or behavior. Check the resulting work and which references were loaded,
not only the skill's wording. For simplification, compare baseline and candidate
on the same tasks; preserve quality before optimizing context. Distinguish
measured results from expectations and report only relevant validation.

An independent reviewer is useful for substantial routing or contract changes:
give it the artifact, representative requests, and acceptance criteria. Verify
its findings, repair material defects, and recheck the affected cases. Avoid
open-ended critique loops or parallel edits to the same instructions.
