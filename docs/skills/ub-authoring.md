# ub-authoring: Create and improve skills

This skill owns all skill work: descriptions, instruction bodies, references,
scripts, assets, moves, and removal. It preserves useful domain knowledge and
constraints while cutting redundant instructions and unnecessary reading.

Activation descriptions should identify the task clearly. Essential constraints
stay in the body; conditional detail gets a focused reference and a specific
read condition. Instructions distinguish genuine invariants from choices where
several implementations are valid. A narrow description edit should remain narrow.

“Use `ub-authoring` to improve this skill's routing without expanding its scope.”
“Package this conversion script as a skill with a tested invocation.”

The resources reference covers executable helpers and output assets: runtime
requirements, paths relative to the installed package, explicit effects, repeat
execution, and meaningful success/failure verification. It does not load for
pure wording changes.

Hook or MCP configuration belongs to `ub-customizations`. Calling an existing
tool from a skill does not itself require integration guidance. Significant
instruction changes benefit from representative usage cases and independent
review against outcomes, not a contest for the shortest wording.

Source: `.agents/skills/ub-authoring/SKILL.md`.
Conditional detail: `.agents/skills/ub-authoring/references/resources.md`.
