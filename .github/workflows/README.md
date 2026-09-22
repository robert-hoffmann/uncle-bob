# GitHub Actions

The repository has two workflows:

| Workflow | Purpose | Local checks |
| --- | --- | --- |
| `quality.yml` | Validate Python, YAML, package/catalog integrity, skill references, and public docs on pushes and pull requests. | `task check`, `npm run check:docs-sync`, `npm run docs:build` |
| `build-docs.yml` | Build and publish the VitePress site through GitHub Pages. | `npm run check:docs-sync`, `npm run docs:build` |

## Quality checks

`quality.yml` runs on pushes to `main` and opened, updated, reopened, or
ready-for-review pull requests. Its Python matrix calls these Taskfile targets:

- `lint-py`
- `lint-yaml`
- `test-repo-catalog`
- `test-package-metadata`
- `test-repo-paths`
- `test-skill-schema`
- `test-repo-maintenance`

The matrix installs Python, uv, and Task, then runs `uv sync`. A separate Node
job installs the locked npm dependencies, runs the documentation-check
regressions, checks documentation synchronization, and builds the public site.
`task check` includes the Node regression tests, so local checks require Node
as well as Python, uv, and Task.

The local pre-commit hooks run Python/YAML lint, repository integrity, and
repository-maintenance regressions. CI additionally validates the public docs.

## Documentation publishing

`build-docs.yml` runs on pushes to `main` or manual dispatch. It installs locked
npm dependencies, validates docs synchronization, builds into `dist/`, and
publishes the artifact with GitHub Pages. The job uses the `github-pages`
environment and serializes deployments with the `pages` concurrency group.

## Maintenance

Keep command descriptions synchronized with `Taskfile.yml`, `package.json`,
and these workflows. When removing or renaming a CI job, check repository
rulesets for required checks that reference the old job name.

Use `task check`, `npm run check:docs-sync`, and `npm run docs:build` after
changes affecting these surfaces. These repository controls validate the
package; adopting projects choose their own engineering checks.
