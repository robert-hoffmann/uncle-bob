# Repository maintenance

These checks validate the authoring repository. They are not dependencies of
installed skills.

| Script | Checks | Task |
| --- | --- | --- |
| `check_repo_catalog.py` | Skill and agent catalogs match the installed payload and plugin paths. | `task test-repo-catalog` |
| `check_package_metadata.py` | Package versions and advertised skill/agent counts agree. | `task test-package-metadata` |
| `check_repo_paths.py` | Canonical paths exist with the expected case. | `task test-repo-paths` |
| `check_skill_schema.py` | Skill frontmatter, local Markdown references, and portable dependency boundaries. | `task test-skill-schema` |

`task test-integrity` runs all four checks. `task test-repo-maintenance` runs
the Python regressions and uses fixtures owned by `tests/repo_maintenance/`.
`task test-docs-sync` runs the Node documentation-check regressions.

All four Python scripts accept `--repo-root` and `--output`. Prefer the Task
wrappers; direct invocation uses `uv run python scripts/repo-maintenance/<script>`.

Reference validation scans every Markdown file within a skill. Markdown links
resolve relative to the containing file. Backticked `references/`, `assets/`,
`scripts/`, and `../ub-*/` paths in prose resolve from the skill root. Fenced
examples are illustrative and are not resolved. Local dependencies must remain
inside the portable skills payload; links to explicitly named sibling skills
are allowed.

Documentation checks also verify published skill pages, catalogs, local links,
and VitePress routes. Pages can use whatever structure explains the skill
clearly; no fixed section count is required.
