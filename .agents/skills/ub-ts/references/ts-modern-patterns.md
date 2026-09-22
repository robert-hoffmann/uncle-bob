# TypeScript runtime and module strategy

Use this reference for compiler, emit, or package-consumer changes.

| Consumer | Configuration decision | Failure to check |
| --- | --- | --- |
| Node runtime | Select the supported Node module mode; honor package module type and actual Node support. | Emitted extensions, ESM/CommonJS interop, package exports. |
| Bundled application | Use the bundler's resolution model; often let it emit while TypeScript checks with `noEmit`. | TypeScript accepting an import the bundler cannot load. |
| Published library | Validate emitted JS and declarations against supported consumers. | Bundler-only imports or aliases escaping into published files. |
| Type-stripping runtime | Use supported erasable syntax and explicit runtime-compatible imports. | Enums, parameter properties, or other constructs requiring transformation. |

For new configurations, `strict` is a useful baseline.
`noUncheckedIndexedAccess` and `exactOptionalPropertyTypes` expose additional
contract gaps, but introducing them into an existing project can be a separate
migration. Use `isolatedModules` for per-file transpilers; consider
`isolatedDeclarations` when declaration tooling requires independent emission.
Check compiler support before adding flags.

`verbatimModuleSyntax` makes import intent explicit; type-only imports must then
be marked appropriately. `moduleDetection: force` is useful for module-based
projects, not a reason to break intentional script globals.

Preserve framework-generated project references and inherited options. For
libraries, run a small consumer check with the published export shape, not only
a source-level check. If JS emission is provided by another tool, confirm that
the declared package exports point to the files it actually produces.

Sources: [choosing compiler options](https://www.typescriptlang.org/docs/handbook/modules/guides/choosing-compiler-options.html),
[module resolution](https://www.typescriptlang.org/tsconfig/moduleResolution.html),
and [Node TypeScript support](https://nodejs.org/api/typescript.html).
