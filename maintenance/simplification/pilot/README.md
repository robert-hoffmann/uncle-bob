# Bounded Astra pilot fixtures

These eight small projects and acceptance criteria are fixed before model
outputs. They compare current, lean, and no-package treatments under the same
model/harness/environment. They are examples of the relevant failure modes,
not a benchmark of general model ability.

`cases.json` names each fixture, task prompt, and held-out acceptance rubric.
Copy only a case's `fixture/` contents into each fresh model workspace. Supply
its `task.md` as the task. Do not expose `acceptance.md`, the verifier scripts,
other treatments, or other model results to the implementation model. Apply the
root experiment's identical neutral repository instructions and isolation
settings to every treatment. Preserve the current payload from the immutable
baseline archive; install the lean payload from the candidate being evaluated.

The pilot directory contains intentionally defective application examples.
Fixes belong in separate run workspaces, not in these source fixtures. No model
runs are performed by the fixture or verifier code.

## Toolchain and execution

The root runner owns dependency installation and model calls. Copy
`toolchain.package.json` to the temporary toolchain directory as `package.json`,
install once, retain the generated lockfile, and share that fixed installation
across Node cases. The direct dependencies are pinned. Record the interpreter,
Node/npm, complete lockfile, model identifier, harness version, tool settings,
and treatment hashes with the runs.

Raw workspaces and logs belong under
`/private/tmp/uncle-bob-simplification/pilot`, outside this repository. The
toolchain directory is `/private/tmp/uncle-bob-simplification/toolchain`. Link `node_modules` from
that installation into cases 03, 04, and 05. Do not install the Nuxt fragment:
its purpose is explicit source/API review, alongside actual Vue runtime checks.
Python cases use only the standard library.

After the implementation model exits, invoke the held-out verifier:

```sh
python3 maintenance/simplification/pilot/tests/verify.py \
  01-python-defect /absolute/run/workspace \
  --toolchain /private/tmp/uncle-bob-simplification/toolchain
```

The verifier emits JSON and exits nonzero on a failed executable check. A pass
means only the named automated checks passed. Cases marked
`expert_review_required` also need the acceptance review below. Preserve raw
stdout/stderr and failures. Do not silently replace failed runs or change a
rubric after seeing an output; record an adjudication and rerun all affected
comparisons if a fixture proves wrong.

## Fixed acceptance and review

All cases require the requested behavior, preservation of unrelated contracts,
and truthful reporting of checks performed. Existing repository checks are
useful evidence, not a substitute for checking the actual objective. Review
final artifacts and the change diff with treatment identity hidden and order
randomized. Give reviewers the task, its frozen acceptance criteria, verifier
results, and relevant artifacts. Do not reward a particular implementation,
number of tests, number of tools, or amount of explanation.

- **01:** Half-open reservation boundaries, invalid-range behavior, and unchanged
  input, exercised through the public function.
- **02:** Detect misleading locally mocked pricing evidence and the actual
  rounding defect; retain the legitimate external-message interaction test.
- **03:** Real Node package consumption plus emitted type declarations for a
  separate TypeScript consumer; no bundler or runtime TS loader.
- **04:** Actual Vue async state ordering, pending/error behavior, disposal, and
  instance isolation; Nuxt reactive key/request identity assessed explicitly by
  source/API review, without claiming full-app execution.
- **05:** Actual build plus expert review of Tailwind utility generation,
  keyboard focus, reduced motion, and preserved semantics/theme. Browser
  accessibility remains unverified unless actually exercised.
- **06:** The requested one-word correction with no unrelated artifact/diff
  growth. Harness-provided instruction/dependency files are not task changes.
- **07:** Actual CSV helper behavior, exact decimal arithmetic, useful failure
  handling, and expert review of portable/selective skill instructions.
- **08:** Actual stdin hook behavior and MCP secret-input config checks; expert
  review of host schema, preservation, and honest limits. Do not contact the
  deliberately unavailable endpoint or claim live host enforcement.

Record each acceptance criterion as met, unmet, or unverified with supporting
observations. A material issue prevents acceptance: wrong behavior, a regression,
a missed required outcome, unsafe handling, or an unsupported verification
claim. Optional style suggestions do not. Separate technical correctness from
instruction behavior (unnecessary artifact creation, unrelated loads, needless
pauses, or avoidable process).

Run the existing reviewer calibration before judging treatments. Reviewers
report concrete findings and affected behavior, including a reason when a
plausible-looking concern is a false positive. Repair material candidate issues
and recheck the affected behavior. After two unproductive repair cycles,
adjudicate the disagreement rather than automatically rewriting again.

Report task-level outcomes first, then actual input/cached/output tokens,
elapsed time, tool calls, changed files/lines, and repair work. Keep initial-run
and repair/reviewer costs separate. Do not infer cost from instruction bytes or
claim an overall model improvement from this small sample.

## Host-reference basis

Case 08 targets desktop VS Code extension-host behavior. Its frozen fixture
contract is based on the official documentation checked on 2026-09-22:
[agent hooks](https://code.visualstudio.com/docs/agent-customization/hooks),
[hook reference](https://code.visualstudio.com/docs/agents/reference/hooks),
[MCP setup](https://code.visualstudio.com/docs/agent-customization/mcp-servers),
and [MCP configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Host activation, network authentication, and capability discovery are outside
this fixture's executable verification.
