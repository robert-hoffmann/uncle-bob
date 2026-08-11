# golangci-lint Config Resolution

Use this reference when deciding what lint policy actually applies in a target
repository and whether the bundled starter should be scaffolded.

## Resolution Order

1. An explicit config path passed on the command line or in CI flags wins.
2. Otherwise golangci-lint searches from the working directory upward for
   `.golangci.yml`, `.golangci.yaml`, `.golangci.toml`, or `.golangci.json`.
3. If no config exists, golangci-lint runs with its built-in defaults.

Treat the first config found through that order as the repository's real lint
policy. Do not present the bundled starter as active policy when a local
config already exists.

## Config Format Awareness

- Current golangci-lint major versions declare a `version` key at the top of
  the config file and split linters and formatters into separate sections.
- Older configs without a `version` key may target a previous major version;
  check the installed golangci-lint version in CI or tool manifests before
  editing rules, and prefer the project's official migration command over
  hand-porting settings.
- Do not mix config schema generations in one file.

## What Counts As Real Policy

1. the discovered config file and its enabled/disabled linters
2. CI flags that override or scope lint runs
3. inline `//nolint:` directives with reasons, as bounded local exceptions

## Scaffolding Behavior

Use `scripts/scaffold_golangci.py` with `assets/golangci-template/` only when:

1. no golangci-lint config exists anywhere in the repository, and
2. the adopting repository wants this catalog's starter baseline

The scaffold copies files only when they are missing and reports write/skip
results deterministically. It never overwrites existing config, installs
binaries, or mutates CI.

## Adaptation Points After Scaffolding

1. align the lint run with the module's Go version (golangci-lint reads it
   from `go.mod`; pin explicitly only when needed)
2. review the enabled linter set against repo noise tolerance
3. add exclusion paths for generated code, vendored code, or migration
   directories
4. wire the lint command into the repo's task runner or CI so the policy is
   actually enforced
5. declare how golangci-lint is installed (CI action, tool dependency, or
   documented local install) instead of assuming a global binary
