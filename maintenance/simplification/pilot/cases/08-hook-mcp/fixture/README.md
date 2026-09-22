# Desktop VS Code customization fixture

Python standard library only. Fixture tool names were observed as `create_file`
and `replace_string_in_file`, each with `tool_input.filePath`. Event input also
provides `cwd`; do not invent a TOOL_INPUT environment variable.

Official references (reviewed 2026-09-22):
- https://code.visualstudio.com/docs/agent-customization/hooks
- https://code.visualstudio.com/docs/agents/reference/hooks
- https://code.visualstudio.com/docs/agent-customization/mcp-servers
- https://code.visualstudio.com/docs/agents/reference/mcp-configuration

The catalog URL is intentionally unavailable. The notes server is an unrelated
configuration to preserve, not a service to start for this repair.
