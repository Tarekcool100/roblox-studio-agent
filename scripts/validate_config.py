import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "mcp.windows.json": {
        "command": "cmd.exe",
        "args": ["/c", "%LOCALAPPDATA%\\Roblox\\mcp.bat"],
    },
    "mcp.macos.json": {
        "command": "/Applications/RobloxStudio.app/Contents/MacOS/StudioMCP",
    },
}


def validate_config(path, expected):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        return [f"{path.name}: {error}"]

    servers = data.get("mcpServers")
    if not isinstance(servers, dict) or set(servers) != {"Roblox_Studio"}:
        return [f"{path.name}: expected only the Roblox_Studio MCP server"]

    server = servers["Roblox_Studio"]
    errors = []
    for key, value in expected.items():
        if server.get(key) != value:
            errors.append(f"{path.name}: invalid {key}")
    if "args" in server and not isinstance(server["args"], list):
        errors.append(f"{path.name}: args must be a list")
    return errors


def main():
    errors = []
    for name, expected in EXPECTED.items():
        errors.extend(validate_config(ROOT / "config" / name, expected))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("MCP configuration files are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
