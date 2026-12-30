# ub-ts: TypeScript consumers and runtime

Use this skill for types, compiler configuration, module resolution, declarations,
and runtime boundaries. It distinguishes what the editor accepts from what the
actual runtime or published package consumer can load.

Node, bundlers, type-stripping execution, and library declaration consumers have
different contracts. Package exports, ESM/CommonJS behavior, emitted extensions,
and type-only imports must agree. Compiler path aliases do not rewrite runtime
imports. External values still need validation beyond annotations.

“Use `ub-ts` to reproduce why this emitted package fails for a Node consumer.”
“Review declaration output without changing the supported compiler floor.”

The runtime reference loads for compiler or package changes. A separate config
reference and bundled starter support requested TypeScript/ESLint scaffolding;
they do not replace active project configuration. Framework-generated settings
remain owned by their framework. A local type fix is not permission to enable
every strict flag or migrate the project.

Source: `.agents/skills/ub-ts/SKILL.md`.
Conditional detail: `.agents/skills/ub-ts/references/ts-modern-patterns.md`.
