import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ConfigTests(unittest.TestCase):
    def test_windows_config(self):
        data = json.loads((ROOT / "config" / "mcp.windows.json").read_text(encoding="utf-8"))
        server = data["mcpServers"]["Roblox_Studio"]
        self.assertEqual(server["command"], "cmd.exe")
        self.assertEqual(server["args"], ["/c", "%LOCALAPPDATA%\\Roblox\\mcp.bat"])

    def test_macos_config(self):
        data = json.loads((ROOT / "config" / "mcp.macos.json").read_text(encoding="utf-8"))
        server = data["mcpServers"]["Roblox_Studio"]
        self.assertEqual(server["command"], "/Applications/RobloxStudio.app/Contents/MacOS/StudioMCP")

    def test_validator(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "validate_config.py")],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_agent_instructions_cover_required_capabilities(self):
        instructions = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        for tool in (
            "script_read",
            "multi_edit",
            "execute_luau",
            "generate_mesh",
            "generate_procedural_model",
            "start_stop_play",
        ):
            self.assertIn(tool, instructions)
        self.assertIn("Never publish", instructions)


if __name__ == "__main__":
    unittest.main()
