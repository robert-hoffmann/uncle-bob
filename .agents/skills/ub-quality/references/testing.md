# Meaningful Testing

Prove changed behavior through the narrowest public surface that provides
realistic confidence. Choose tests for the risk and boundary being changed,
not to satisfy a quota or a universal test-category preference.

## Regression and behavior checks

For a reported defect, reproduce its actual failure path before fixing it,
preferably with a failing regression test. Confirm the failure is caused by the
defect rather than setup, then verify the same test after the fix. For new
behavior, use test-first development where it clarifies the expected outcome.
If the environment prevents reproduction, explain the gap and use the best
available check without claiming the defect was reproduced.

Assert the observable contract and relevant boundary/error cases. An
interaction assertion can be sufficient when the contract is emitting an event
or invoking a boundary; it needs another outcome check only when the claimed
behavior extends beyond that interaction. Avoid tests that merely mirror the
implementation or restate static type guarantees. Runtime validation still
needs tests when data crosses an untrusted boundary.

Keep scenarios readable (DAMP): make the setup, action, and expected behavior
clear in each test. Share useful setup without abstracting away the scenario's
meaning or forcing readers through layers of helpers to understand an assertion.

## Realism and test doubles

Do not mock the local behavior the test claims to prove. Use doubles for
external, unsafe, slow, or nondeterministic boundaries, with realistic contracts
and failure behavior. A test dominated by canned responses may validate its own
fixture rather than the application.

Keep most checks fast and focused. Add integration or contract checks when
behavior depends on storage, processes, files, or network boundaries. Exercise
critical user journeys through a suitable component, API, or end-to-end surface
when a narrow unit test cannot establish the result. There is no blanket
no-mock or E2E-only rule.

## Interpreting evidence

Judge evidence against the contract. A focused snapshot can verify serialized
output; a no-throw assertion on the reproduced failing path can prove a crash
regression is fixed. A render smoke test can verify a rendering contract, but
cannot establish unrelated interaction behavior. Add checks only for a meaningful
gap in the claim. Coverage identifies exercised code rather than correctness.
Review surviving mutations when mutation testing is already relevant, without
making it a universal gate.

Run focused checks first, then the broader checks justified by affected
interfaces and repository requirements. Treat new failures and flaky behavior
as unresolved evidence, not something to hide with repeated retries or weakened
assertions. If quarantine is needed, make the limitation and follow-up visible.
Report checks actually run and distinguish environment limitations from a pass.
