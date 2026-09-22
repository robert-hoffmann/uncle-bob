---
name: ub-ts
description: Diagnose and change TypeScript types, compiler configuration, module resolution, declarations, and runtime boundaries. Use alongside a framework skill only when the issue depends on that framework's behavior.
---

# UB TypeScript

Match the installed compiler, runtime, package exports, and build pipeline.
Existing `tsconfig` inheritance and framework-generated settings are the starting
point. Verify version-sensitive flags or module behavior in official docs;
do not turn a type fix into an unrelated compiler upgrade.

## Runtime and module contracts

- Choose module resolution for the consumer that actually loads the code:
  Node, a bundler, a published library's consumers, or a type-stripping runtime.
  A configuration that passes the editor can still emit unusable imports.
- Keep type-only imports explicit where the emit pipeline requires it. Check
  ESM/CommonJS boundaries, package `type` and `exports`, and relative extensions
  together rather than changing one flag in isolation.
- Type stripping does not transform TypeScript-only runtime constructs. Use an
  erasable subset when that is how the code executes.
- Compiler `paths` aliases do not by themselves rewrite runtime imports.
  Verify emitted code and declarations against their actual consumers.

For compiler or package changes, read
[ts-modern-patterns.md](references/ts-modern-patterns.md) for the runtime matrix.

## Type contracts

- Validate untrusted data at runtime; an annotation or assertion cannot do that.
  Use `unknown` and narrowing at external boundaries.
- Model meaningful variants with discriminated unions. Prefer inferred local
  types and explicit public contracts; avoid assertions that conceal a mismatch.
- Use `satisfies` when checking a shape while preserving useful inference.
  Introduce generic or conditional types only when they express a real
  relationship callers need.
- Prefer strict checking for new projects. Adopt additional flags deliberately;
  a local code change does not require rewriting the project's compiler policy.
- Keep type-level checks separate from behavioral tests. For a published package,
  check consumer imports and declarations as well as the source typecheck.

Frameworks own their generated configs and runtime semantics. Use `ub-vuejs` or
`ub-nuxt`, when available, only for issues involving those contracts.

## Optional starter

Read [ts-config-resolution.md](references/ts-config-resolution.md) when adding
requested TypeScript or ESLint scaffolding. The bundled assets are starting
points to adapt, not replacements for active project configuration.

Primary references: [compiler options](https://www.typescriptlang.org/tsconfig/)
and [module guidance](https://www.typescriptlang.org/docs/handbook/modules/guides/choosing-compiler-options.html).
