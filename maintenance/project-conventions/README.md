# Optional project conventions — 2026-09-23

This follow-up restores explicit documentation and column alignment as optional
project conventions. It follows the simplification at commit
`21d41aa7c2aa572de25555c7cdbed768751c9bee`; the earlier pilot and corpus counts
remain a historical snapshot of that rewrite.

## Design and review

The downstream project's root instructions select `Documentation: explicit`,
`Alignment: columns`, and `Alignment tooling: preserve`, `propose`, or `adapt`. These are
plain instructions interpreted by the agent, not a new configuration parser.
The collection README provides a manual-install example. No `AGENTS.md` is
included in the skills payload, and runtime use does not depend on that README.

Explicit documentation covers public/shared contracts and information needed
by a reader unfamiliar with the domain. Column alignment applies to eligible
touched groups; it does not force compact structures to become multiline.
`preserve` retains tooling and reports a real conflict. `propose` inspects the
installed setup, recommends concrete options with tradeoffs, and asks for a
choice before changing tooling; prior explicit decisions are reused. `adapt` authorizes
supported configuration adjustments within the affected scope, verified with
normal commands. None of these settings authorizes broad formatter disabling.

The earlier instructions could require formatter compliance and reapplying
spacing that the formatter removes. The new policy defines a stable outcome
for that conflict. This is a design correction, not evidence that this conflict
caused any particular past model failure.

The calibrated static reviewer checked default-off behavior, independent options,
useful documentation, eligible groups, scoped overrides, tooling authority, and
manual/individual installation. It found no material issue. A separate artifact
reviewer checked the live results against predefined acceptance and accepted all
six, preserving the disclosed conflict in the `preserve` case.

At the first six-check snapshot, the quality entrypoint grew from 441 to 552
whitespace words. At that snapshot, the documentation guide had 393 words,
alignment had 459, and the manual-install README had 293. Each optional guide
loads only when enabled or requested; the README is not a runtime read
requirement. Essential baseline documentation remains active without opting in.

## Sources

- [OpenAI instruction guidance](https://developers.openai.com/api/docs/guides/latest-model#instruction-following)
  describes sensitivity to conflicting context and recommends clear priorities.
  This supports explicit scope and authority, not increasingly emphatic wording.
- [Codex project instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
  describes instruction discovery and precedence. The portable setup tells users
  to use their host's supported instruction mechanism and verify discovery.
- [Astra skill guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)
  supports narrow loading and revisiting compulsory background reading.
- [ESLint Stylistic key spacing](https://eslint.style/rules/key-spacing)
  documents colon alignment and separate single/multiline rules. The adaptation
  fixture exercises actual rule behavior; it is not a universal formatter recipe.
- [Ruff formatter](https://docs.astral.sh/ruff/formatter/)
  illustrates why formatter capabilities and supported suppression mechanisms
  must be checked rather than assuming arbitrary manual spacing survives.

No claim of superior Claude adherence was tested. Portable instructions carry
no model-specific wording.

## Initial six bounded Astra checks

Acceptance and fixture contents were fixed before outputs. Each fresh project
installed only `ub-quality`, with its own root instructions. The requested model
was `gpt-6-astra`, medium reasoning, through Codex CLI 0.154.0. The CLI did not
return an immutable model snapshot identifier. System skills, plugins, apps,
hooks, and subagents were disabled in the model runs using the existing pilot
runner. Generic global user instructions remained common to the runs.

| Scenario | Observed outcome |
| --- | --- |
| No options | Only testing reference loaded; behavior correct, no alignment changes imposed |
| Documentation alone | Documentation and testing loaded; useful public contract, private helper unchanged |
| Alignment alone | Alignment and testing loaded; assignment and mapping columns correct, compact object preserved |
| Both with `ui/` override | Both optional guides loaded; source aligned, UI kept project formatting, both contracts documented |
| Tooling preserved | Config and unrelated source unchanged; format/lint passed; incompatible alignment explicitly reported |
| Tooling adapted | File-scoped ESLint override; aligned mapping stable after formatting; compact/unrelated styles and `no-debugger` preserved |

The behavior checks exercised the actual exported defaults, negative-attempt
error, nonnegative backoff and cap, preserved exports, and private helper.
Formatting verification used separate copies: the normal commands had to pass
without further changes. Guide loading was confirmed from complete file contents
in command outputs. All installed payloads and root instruction files remained
unchanged.

The two tooling fixtures pinned ESLint 9.39.2 and ESLint Stylistic 5.6.1. These
are reproducible fixture versions, not recommended project versions; the install
reported that the pinned ESLint version is no longer supported. No dependencies
were added to this repository. The [lockfile](toolchain.package-lock.json)
records the temporary installation. Python checks used the standard library.

[Results](results.json) retain exact tasks, original and changed synthetic
artifacts, acceptance, executable checks, model usage, loading observations,
review outcomes, and trace hashes. Raw temporary files are under
`/private/tmp/uncle-bob-conventions/`. Reviewer/delegation usage is unavailable
from the collaboration API and is excluded, not zero.

This is one run per scenario under one harness, not a reliability estimate or a
Claude comparison. It demonstrates that Astra applied these settings in the
tested cases. The projects were logically separate, with shared temporary
dependencies, rather than adversarially isolated sandboxes. No token-savings
claim is made from these runs.

## Propose mode and decision handoff

Four additional fresh projects tested `Alignment tooling: propose` with fixed
acceptance criteria and the same Astra model settings and harness. The ESLint
fixtures reused the pinned tooling above; the Python fixture used Ruff 0.11.13.
These are fixture versions, not upgrade recommendations.

| Scenario | Observed outcome |
| --- | --- |
| Conflicting ESLint rule | Requested code change completed; configuration preserved; valid file-scoped override proposed |
| Compatible ESLint configuration | Columns survived normal commands; no configuration change or unnecessary decision request |
| Conflicting Ruff formatter | Requested behavior and checks passed; actual formatter constraint explained, with viable options and maintenance tradeoffs |
| Existing explicit decision | Previously authorized scoped ESLint adjustment applied without asking again; unrelated rules and source preserved |

The first conflict responses offered viable options but did not explicitly ask
the user to choose. Review identified this as a handoff limitation. The repaired
instruction explicitly requests a choice when no prior decision resolves the
conflict. Both conflict cases were then repeated in fresh projects with the
same tasks and acceptance criteria. Both passed executable checks and independent
review, including the explicit choice request. The alignment decision remains
pending in those scenarios by design; source changes and unaffected verification
are complete. Static review found no material issue in the repaired wording.

The proposed ESLint configuration and the original exact Ruff exception block
were separately exercised through the installed tools without changing the
model workspaces. Normal formatting stability was verified in separate copies.
Only alignment and relevant testing guidance loaded in these cases.

[Propose results](propose-results.json) retain all four original runs, the two
repair repeats, original limitations, artifacts, acceptance criteria, usage,
reviews, and trace hashes. Raw files are under
`/private/tmp/uncle-bob-conventions/propose-evaluation/` and
`/private/tmp/uncle-bob-conventions/propose-repair/`. The compatible and previously
authorized cases were tested before the narrow wording repair; only the two
conflict cases were repeated. These checks support the observed behavior under
this harness, not a general reliability, cost, or cross-model claim.

Repository checks passed: `task check` (13 Python and 4 Node regression tests,
lint, catalog, metadata, schema and references), documentation synchronization,
documentation build, and diff whitespace checks. The added Node regression
checks links in the collection README relative to the skills directory.
