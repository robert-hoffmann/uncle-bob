# Configure skills for your project

Copy the selected skill directories into your host's skill location, including
their references and resources. Keep this README beside them as a setup reminder.
Install `ub-quality` to use the optional conventions below.

Append the example to **your project's root `AGENTS.md`**, preserving existing
instructions. Do not create an `AGENTS.md` inside the skills folder or copy this
repository's factory instructions. If your host uses another instruction file,
include or import the guidance there. These are instructions interpreted by the
agent, not settings parsed by the host.

```md
## Uncle Bob conventions

For source-code edits and reviews, use the installed ub-quality skill.
- Documentation: explicit
- Alignment: columns
- Alignment tooling: propose

Apply enabled conventions to touched code and related groups, following the
corresponding guides in ub-quality.
```

| Setting | Choices |
| --- | --- |
| Documentation | `explicit`: load the documentation guide; `standard` or omitted: baseline contract/rationale guidance |
| Alignment | `columns`: align eligible related groups; `project` or omitted: existing project formatting |
| Alignment tooling | `preserve` or omitted: keep configuration and surface conflicts; `propose`: inspect the setup and recommend concrete options for the user's choice; `adapt`: authorize supported, scoped configuration changes and verify them |

The options are independent; tooling adaptation only applies with `Alignment:
columns`. It does not authorize replacing tools, adding dependencies, or broadly
disabling formatting. Scope settings in plain language, for example: “For `ui/`,
use `Alignment: project`; keep `Documentation: explicit`.”

The example uses `propose`: when installed tooling conflicts with alignment,
the agent explains the cause and supported options, with a concrete config
example where possible, and asks you to choose. Configuration stays unchanged until you choose an
option; unaffected work continues. No conflict means no setup discussion.

The optional guides cover [documentation](ub-quality/references/documentation.md)
and [alignment](ub-quality/references/alignment.md). They load for enabled
conventions or explicit requests, without implying a repository-wide rewrite.

Verify that your host sees the project instructions; reopen the session if it
loads them only at startup. Try a small code change and inspect the actual diff
and formatter output to confirm that the selected conventions were applied.
