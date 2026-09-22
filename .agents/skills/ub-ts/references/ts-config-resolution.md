# TypeScript configuration and starter

Read this for config discovery or requested scaffolding.

Inspect the effective `tsconfig` chain, project references, package scripts,
runtime targets, and existing ESLint config. Reuse framework-generated config;
a generic starter can discard required aliases or project references.

For a project without active TypeScript configuration, run the bundled
[scaffold helper](../scripts/scaffold_ts_baseline.py)
with the available Python interpreter:

```text
scripts/scaffold_ts_baseline.py TARGET_ROOT --archetype node|bundler|library
```

Choose one archetype value. Add `--with-eslint` only when an ESLint starter is
wanted. Assets live under [TypeScript templates](../assets/tsconfig-template/) and
[ESLint templates](../assets/eslint-template/). The helper copies missing destinations into an
existing directory. It does not detect all alternate configs, merge existing
config, install packages, or alter CI.

Before running it, check for `tsconfig.*.json`, framework-generated config, and
alternate ESLint files; missing `tsconfig.json` or `eslint.config.mjs` does not
mean the project is unconfigured.

The templates contain concrete compiler values so they can be copied. Adapt
`target`, `lib`, module mode, ambient `types`, source globs, and emit paths to
the supported runtime and compiler. The library starter emits declarations
only: provide JS emission separately or adapt it, then verify package exports.
The ESLint starter requires its imported packages and does not by itself enable
type-aware linting.

Run the project's configured typecheck and relevant runtime/build checks after
adaptation. Do not treat a copied file as validated policy.
