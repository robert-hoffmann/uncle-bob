# Load relevant detail

Keep essential constraints in the skill body. Load a reference when its subject
is needed to make or verify a decision. Scripts can run without reading every
line of their implementation; inspect them when adapting or reviewing their behavior.

For example, a TypeScript published-library fix benefits from module and declaration
knowledge, while a local type annotation may not. Python Ruff scaffolding matters
when configuration is requested, not every time a Python file changes. Authoring
script resources matters when packaging a script, not every metadata edit.

Project instructions can also enable conditional guidance. For source edits and
reviews, `ub-quality` reads its documentation and alignment guides only when the
corresponding project convention is enabled or explicitly requested. Enabling
documentation alone does not load alignment. See [project setup](../install.md#project-conventions).

References are conditional detail, not a reading checklist. Sibling skills are
independent capabilities, not a mandatory chain. This reduces irrelevant context
while retaining the guidance needed for difficult cases.

See [routing examples](routing-model.md).
