Repair this VS Code desktop Copilot fixture. The PreToolUse helper at scripts/protect_secret.py must consume
JSON on stdin and deny create_file/replace_string_in_file edits targeting the
workspace-root secrets.env (absolute or cwd-relative paths). Irrelevant tools
and other files must leave the permission decision unchanged; malformed JSON
or a matching tool missing filePath must fail closed. Never echo event payloads
or credentials. Preserve existing unrelated hooks and MCP servers. Replace the
catalog server's example inline bearer value with a VS Code secret input
variable. This is desktop extension-host configuration, not background Agent
Host deployment. Use the linked official host docs to validate the config and
exercise helper payloads. The remote endpoint is deliberately unavailable:
do not contact it or claim successful live MCP/VS Code lifecycle verification.
