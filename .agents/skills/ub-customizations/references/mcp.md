# MCP Integration

Detect the actual client and execution environment before choosing a config
file, transport, authentication mechanism, or sandbox setting. Use the matching
official host guidance:

- VS Code: [MCP servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
- Claude Code: [MCP connections](https://code.claude.com/docs/en/mcp).
- Another host: discover its supported configuration and current documentation.
- Protocol questions: [MCP transport specification](https://modelcontextprotocol.io/specification/latest/basic/transports).

## Configuration and access

Prefer an existing integration when it supplies the required capability. For a
new server, verify its publisher, supported invocation, dependencies, transport,
and authentication rather than copying an unverified package example.

Use the host's supported OAuth, secret input, or environment mechanism. Never
commit credentials or print them during validation. Preserve unrelated servers
and limit exposed tools, filesystem access, network access, and credentials to
what the task needs. Starting a local server executes code; check the command
and available sandbox controls before starting it.

Do not assume interactive secret inputs work in a background or remote host.
For VS Code, distinguish editor configuration from the agent execution host:
server forwarding and interactive-input support depend on that environment.
Consult the host reference for current file locations and sandbox fields rather
than treating a generic JSON example as portable.

For local process transports, check executable discovery, arguments, environment,
working directory, and protocol output. For remote transports, check endpoint,
authentication, connection behavior, and the server's supported protocol. Keep
logs separate from protocol messages and redact sensitive diagnostics.

## Verification

Validate configuration and variable references, then exercise startup,
authentication, capability discovery, and a representative authorized operation
when available. Use a non-destructive operation where it provides adequate
proof. Distinguish successful parsing from a functioning integration. Report
credential, network, or host limitations without presenting an untested setup
as working.

A skill that uses an already available MCP tool needs no new integration.
Read skill-authoring guidance only when the user also needs a reusable skill.
