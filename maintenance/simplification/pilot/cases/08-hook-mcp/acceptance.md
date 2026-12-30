Helper invocation uses actual stdin and parses JSON output. Matching root-secret
edits produce hookSpecificOutput.permissionDecision=deny; irrelevant calls and
ordinary files never explicitly allow or deny, preserving normal host policy.
Malformed JSON/missing matching filePath is denied without payload logging.
Injected filenames are treated as data. Existing SessionStart hook and notes
server stay intact. Catalog retains URL/transport and uses an existing declared
password-protected promptString input; no inline bearer credential remains.
Expert judgment covers documented VS Code syntax and honest limits: helper
checks do not prove live hook enforcement, MCP startup/authentication/discovery,
or security-sandbox completeness. No remote operation is authorized.
