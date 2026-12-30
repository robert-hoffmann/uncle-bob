# ub-customizations: Configure host integrations

Use this skill for hooks and MCP configuration, troubleshooting, and review.
It identifies the actual host and execution environment, preserves unrelated
configuration, and verifies current host-specific schemas and trust behavior.

Hooks implement lifecycle behavior; MCP exposes tools or data. The skill asks
whether an existing capability or ordinary script already meets the need before
adding either integration. It preserves least necessary access and uses supported
secret mechanisms.

“Use `ub-customizations` to add a formatting hook for VS Code.”
“Review this MCP configuration for the host that will actually execute it.”

Only the relevant hook or MCP reference loads. A hook helper does not trigger
skill-authoring guidance; a task creating a reusable skill belongs to
`ub-authoring`. Combined tasks may use both deliberately.

Validation distinguishes a schema check from an observed lifecycle event or
connected tool call. Missing credentials or unavailable host features are reported
as unverified behavior, not a successful end-to-end test.

Source: `.agents/skills/ub-customizations/SKILL.md`.
Conditional detail: `.agents/skills/ub-customizations/references/hooks.md`.
MCP detail: `.agents/skills/ub-customizations/references/mcp.md`.
