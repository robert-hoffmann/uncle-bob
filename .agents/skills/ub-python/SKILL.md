---
name: ub-python
description: Write and review Python code, tests, typing, data validation, packaging, and tooling. Use for Python implementation or Python-specific runtime and type-checking problems.
---

# UB Python

Use the project's supported Python floor, dependency versions, and configured
tools. Check `pyproject.toml`, environment files, lockfiles, and CI when those
constraints matter. Verify unfamiliar or version-sensitive behavior against
official documentation; an unrelated edit is not a runtime or dependency upgrade.

## Contracts and data

- Type public interfaces and non-obvious boundaries. Prefer inference and simple
  concrete types internally; use `Protocol` or collection interfaces when they
  express an actual caller contract.
- Static annotations do not validate external data. Validate file, HTTP,
  environment, and queue inputs at entry points using the existing validation
  library or explicit checks. Keep transport parsing out of domain logic.
- Use dataclasses for internal records when useful, with factories for mutable
  defaults. Choose validation models when parsing or runtime constraints justify
  them; do not introduce a model framework for a simple container.
- Use typing features supported by the project. A backport can supply a missing
  symbol but cannot make newer syntax parse on an older interpreter.

## Runtime behavior

- Keep resource cleanup explicit with context managers or `finally`. Preserve
  exception causes and catch failures at a boundary that can handle them.
- For concurrent I/O, use structured task lifetimes where supported. Define
  timeout and cancellation behavior; do not swallow cancellation accidentally.
  Async code should not block the event loop with synchronous I/O.
- Match concurrency to the workload rather than making every API asynchronous.
  Prefer streaming when input size makes eager loading inappropriate.
- Keep scripts direct and libraries cohesive. Add layers or dependencies when
  they solve a concrete boundary or reuse problem.

Use the repository's environment-aware runner and existing lint, type, and test
commands. For changed behavior, test the actual implementation and relevant
failure paths; type checking alone cannot prove runtime validation.

## Optional Ruff starter

For Ruff discovery or requested scaffolding, read
[ruff-config-resolution.md](references/ruff-config-resolution.md). The bundled
helper copies an adaptable starter; it does not install tools or configure CI.

Sources for version-sensitive decisions: [Python documentation](https://docs.python.org/3/),
[typing](https://docs.python.org/3/library/typing.html), and the installed
validation library's official documentation.
