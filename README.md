# roblox-studio-agent

A local agent setup for Roblox Studio. It uses the official Studio MCP server so an MCP-compatible coding editor can implement Luau scripts, inspect and edit instances, generate meshes and procedural models, and run playtests.

## Included

- `AGENTS.md`: agent identity, workflow, safety restrictions, and verification rules.
- `config/mcp.windows.json`: Windows Studio MCP configuration.
- `config/mcp.macos.json`: macOS Studio MCP configuration.
- `scripts/validate_config.py`: validates both MCP configuration files.
- `tests/test_config.py`: standard-library tests for the configuration and agent instructions.

## Prerequisites

- The latest Roblox Studio.
- An MCP-compatible coding editor, such as VS Code, Cursor, Claude Code, or Codex CLI.
- Python 3 for the optional configuration tests.

## Connect Roblox Studio

1. In Roblox Studio, open **Assistant → … → Manage MCP Servers** and enable **Enable Studio as MCP server**.
2. Merge the configuration for your operating system into your editor's MCP settings:
   - Windows: `config/mcp.windows.json`
   - macOS: `config/mcp.macos.json`
   You can also use Studio's **Quick connect** option for a supported editor.
3. Restart Studio and the editor, then confirm the green connected-client indicator in Studio's MCP settings.
4. Open this repository folder in your editor and start a chat. The editor's agent should read `AGENTS.md` for its instructions.

## Example requests

- "Inspect the current place and list the scripts in ServerScriptService."
- "Create a server script that awards a badge when a player touches a part. Show the plan before editing."
- "Generate a futuristic crate mesh and add it to Workspace after showing me the result."
- "Build a small procedural obstacle course, then playtest it and report console errors."

## Validate the project

```bash
python scripts/validate_config.py
python -m unittest discover -s tests -v
```

## Limits and safety

- The agent runs locally on the computer with Roblox Studio. The Studio MCP server uses local `stdio`; it is not a hosted Mistral deployment.
- MCP clients can read and modify places you can open in Studio. Only connect clients you trust.
- The agent instructions require approval for destructive edits, saving, paid assets, uploads, and publishing. Publishing is never allowed by the agent.
- Generated Luau and models must be reviewed. These tests validate project configuration only; they do not test a live Roblox Studio connection.
