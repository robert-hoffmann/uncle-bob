---
name: ub-customizations
description: Configure, review, or troubleshoot agent hooks and MCP integrations for the target host. Use for lifecycle automation, transport, authentication, permissions, and integration validation; use ub-authoring for skill creation or instruction edits.
---

# UB Customizations

Own host integration, not skill authoring. Inspect the actual host, execution
environment, existing configuration, and desired behavior. Reuse an available
capability when it already meets the need; choose a hook for lifecycle behavior
and MCP for tool or data access. A local script may be sufficient without either.

## Load only the relevant path

- For hook configuration or its helper script, read
  [Hooks](references/hooks.md).
- For MCP configuration, authentication, or connection issues, read
  [MCP](references/mcp.md).
- Read both only when the task involves both integrations. Use `ub-authoring`
  only when the request also creates or changes a reusable skill. A hook helper
  is not itself a reason to load skill-authoring guidance.

## Shared constraints

Verify current official host documentation for configuration fields, supported
events, capability limitations, and trust behavior. Do not copy one host's
schema into another or assume an editor and its remote agent use the same
configuration. If the host is unclear and cannot be discovered, ask before
choosing host-specific files.

Preserve unrelated configuration. Keep permissions and tools limited to the
task, and use supported secret mechanisms rather than committed credentials.
Make meaningful execution or access changes explicit. Respect the host's trust
and approval controls instead of adding a separate approval ceremony.

Validate the chosen artifact and relevant behavior. Separate static validation
from an actual lifecycle event or connected tool call. Report what works and
what remains unverified, such as missing credentials or unavailable host
features, without imposing a fixed response template.
