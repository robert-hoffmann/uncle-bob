# Scripts and Assets

Read this when a skill creates or changes executable helpers, templates, data,
or other resources used in output. Keep each resource tied to a concrete task;
resources are not a reason to turn a small skill into a framework.

## Executable helpers

Use a script when deterministic transformation or repeated logic is more
reliable than repeatedly generating equivalent code. Prefer the target
project's supported runtime and libraries; state additional dependencies.

Define the invocation, required inputs, meaningful defaults, outputs, exit
status, and material failure behavior. Resolve bundled resources relative to
the installed skill or script, rather than assuming the author's working
directory. Make destinations and side effects explicit; do not silently install
dependencies, mutate CI, or overwrite project configuration.

Validate untrusted inputs. Keep secrets out of arguments likely to be logged,
source files, and output; use the host's supported secret mechanism. Keep writes
within the requested destinations and avoid destructive cleanup as an implicit
step. Make repeat execution predictable where the task needs it.

Exercise a representative success path and the important malformed-input or
failure case. For file-producing helpers, inspect the result, not just the exit
code. Explain invocation and constraints in the skill; do not force the agent
to read script source before every supported invocation.

## Output assets and configuration starters

Keep templates and data in `assets/` when they are output inputs, rather than
instructions the model must read. Read only assets needed for the requested
output. Distinguish template placeholders from real credentials or project
values.

Inspect existing configuration before adopting a starter. Reconcile with the
project's conventions; do not overwrite functioning configuration or introduce
a toolchain merely to match a house preference. Preserve licenses and required
attribution for reused resources.

Validate generated artifacts with the target format or tool. Keep useful
examples close to their contract and remove redundant walkthroughs. A resource
should be runnable or usable from the installed package without depending on
the skill author's repository.
