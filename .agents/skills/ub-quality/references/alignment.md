# Column alignment

Apply when the project enables `Alignment: columns` or the user requests this
guide. Columns help readers compare related names and values and spot omissions
or inconsistent patterns. Within the enabled scope, use them in eligible touched
groups rather than treating alignment as an optional finishing touch.

## Align related groups

An eligible group contains two or more adjacent, related declarations or entries
with the same separator role. Examples include variable assignments, object or
dictionary entries, type fields, and CSS declarations, including embedded script
and style blocks. Align the group's primary separators (`=` or `:`) with spaces
before them and one space after them:

```ts
const retries   = 3;
const timeoutMs = 5000;

const limits = {
  retries   : 3,
  timeoutMs : 5000,
};
```

Use the longest left-hand expression in that logical group to locate the
separator column. Align the affected group, including adjacent entries needed
to keep its column coherent. Keep unrelated declarations and separate groups
independent; do not build one column across a file. Preserve continuation
indentation and align only the common outer separator, not every punctuation
mark inside an expression.

Keep compact single-line structures compact when they are already clear.
Do not expand calls, imports, markup, or literals just to make them alignable.
If padding would exceed the project's line limit, keep that group compact or
split it only where its meaning supports separate groups. Preserve syntax and
behavior; never alter meaningful whitespace in strings, templates, or data.
Generated and minified files are outside this convention.

## Make the result stable under tooling

Check the active formatter and linter for the affected files. Use existing
alignment-preserving settings where available. `Alignment tooling` controls
changes made specifically to support this convention:

- `preserve` (default): keep formatter/linter configuration unchanged. If it
  removes or rejects alignment, use its formatting and report the specific
  conflict. No tooling investigation or change proposal is required.
- `propose`: when a real conflict exists, inspect the installed tools, versions,
  and effective configuration for the affected files. Present viable options
  for that setup, their scope and tradeoffs, and a recommendation. Include a
  concrete configuration snippet or proposed diff when supported. Keeping the
  current formatting is a valid option; discuss tool replacements only if the
  existing setup cannot preserve alignment. If no existing explicit decision
  resolves the conflict, ask the user to choose an option. Keep configuration
  unchanged until that option is authorized. Complete unaffected work using current tooling while awaiting
  that choice. Without a conflict, apply the convention without an interview.
- `adapt`: make the smallest supported configuration adjustment for the affected
  scope and verify it with normal formatting and lint commands. This setting
  authorizes those adjustments; no extra approval is needed for that scope.
  Keep unrelated checks enabled. Replacing the formatter, adding dependencies,
  or disabling formatting broadly requires separate project or user direction.

Do not assume every formatter supports alignment. If `adapt` cannot produce a
stable result within that scope, preserve tooling and report the unresolved
conflict and available options. Continue work that is unaffected.
Do not repeatedly restore spacing that the formatter removes or claim both
requirements passed when they conflict. Avoid broad formatter disabling and
scattered suppression comments as an automatic workaround.

Review the final diff after formatting: eligible touched groups should retain
their columns, and unrelated code should remain unchanged. A real unresolved
tooling conflict belongs in the result; successful alignment needs no special
report section.
