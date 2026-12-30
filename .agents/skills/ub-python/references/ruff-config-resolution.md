# Ruff configuration and starter

Read this when resolving Ruff configuration or adding a requested starter.

Use the project's runner and validation command. Ruff discovers the nearest
configuration for each file; parent settings are not merged implicitly.
In one directory, `.ruff.toml` takes precedence over `ruff.toml`, then
`pyproject.toml` with `[tool.ruff]`. Inspect `extend` and CLI overrides before
assuming which rules apply.

For a repository without active Ruff configuration, the optional
[scaffold_ruff.py](../scripts/scaffold_ruff.py) helper takes `TARGET_ROOT` and copies
the [Ruff starter](../assets/ruff-template/ruff.toml) into that existing directory. Run it with
an available Python interpreter. It skips an existing destination; it does not
detect every alternate or parent config, install dependencies, or change CI.

Before adoption, inspect alternate config locations and adapt the rule set,
include/exclude paths, first-party modules, and test exceptions. With normal
config discovery, Ruff can infer the Python target from `requires-python` in
the adjacent `pyproject.toml`; set `target-version` explicitly when inference
does not describe the supported floor. Passing `--config` disables that
inference. Use the local formatter's normal output.

See [Ruff configuration](https://docs.astral.sh/ruff/configuration/) for exact
discovery and inheritance behavior.
