# Hooks

Hooks depend on the host's lifecycle and execution environment. Read the
relevant official documentation before choosing events or copying a schema:

- VS Code or Copilot in VS Code: [Agent hooks](https://code.visualstudio.com/docs/agent-customization/hooks).
- Claude Code: [Hooks reference](https://code.claude.com/docs/en/hooks).
- Another host: discover its supported mechanism and current official schema;
  do not assume VS Code or Claude Code compatibility.

## Contract and scope

Identify configuration discovery and precedence, event payload, working
directory, runtime, timeout, and exit/output semantics. Distinguish advisory
checks from behavior intended to block execution. Confirm hooks are enabled in
the actual host and environment; configuration alone does not establish that a
control runs or cannot be bypassed.

For VS Code command hooks, structured event input arrives on stdin; do not
invent environment variables for the payload. Verify the selected event's
output and blocking semantics in the host reference. Similar event names in
another host are not proof of identical behavior.

Use a small command for simple logic and a helper for substantial behavior.
Parse inputs safely; treat tool arguments, filenames, and event text as data,
not shell code. Keep protocol output separate from diagnostics. Avoid secret
logging, broad workspace rewrites, recursive triggering, and running an
expensive suite on every edit. A shell-command deny-list is not a security
boundary; rely on actual permissions and sandbox controls for enforcement.

## Verification

Preserve other hooks and scope the new behavior to relevant events or paths.
Test a matching event, an irrelevant event, and the material command failure or
timeout case. Verify actual host behavior when it matters whether execution is
blocked, warned about, or continued. Do not infer this from a helper's exit code
alone. Report any lifecycle behavior that could not be exercised.
