"""Static contract tests for the first-party Claude Code and Gemini CLI packages."""
from __future__ import annotations

import json
import re
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLAUDE = ROOT / "extensions" / "claude-code" / "keefe-orchestrator"
GEMINI = ROOT / "extensions" / "gemini-cli" / "keefe-orchestrator"


def frontmatter(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, flags=re.DOTALL)
    if not match:
        raise AssertionError(f"{path}: missing YAML frontmatter")
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields, text[match.end():]


class MultiAgentExtensionTests(unittest.TestCase):
    def test_claude_plugin_manifest(self):
        manifest = json.loads((CLAUDE / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "keefe-orchestrator")
        self.assertRegex(manifest["version"], r"^\d+\.\d+\.\d+$")
        self.assertTrue((CLAUDE / "skills" / "orchestrate" / "SKILL.md").is_file())

    def test_claude_agents_have_unique_names_and_contracts(self):
        agent_files = sorted((CLAUDE / "agents").glob("*.md"))
        self.assertEqual(len(agent_files), 8)
        names = []
        for path in agent_files:
            fields, body = frontmatter(path)
            names.append(fields.get("name"))
            self.assertTrue(fields.get("description"), path)
            self.assertIn("model", fields)
            self.assertTrue(body.strip(), path)
        self.assertEqual(len(names), len(set(names)))
        self.assertEqual(set(names), {"planner", "task-router", "researcher", "implementer", "reviewer", "qa", "security-auditor", "context-auditor"})

    def test_gemini_extension_manifest_and_command(self):
        manifest = json.loads((GEMINI / "gemini-extension.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["name"], "keefe")
        self.assertEqual(manifest["contextFileName"], "GEMINI.md")
        command = tomllib.loads((GEMINI / "commands" / "orchestrate.toml").read_text(encoding="utf-8"))
        self.assertIn("{{args}}", command["prompt"])
        self.assertTrue((GEMINI / "GEMINI.md").is_file())
        self.assertTrue((GEMINI / "skills" / "orchestrate" / "SKILL.md").is_file())

    def test_gemini_agents_have_unique_names_and_restricted_tools(self):
        agent_files = sorted((GEMINI / "agents").glob("*.md"))
        self.assertEqual(len(agent_files), 8)
        names = []
        for path in agent_files:
            fields, body = frontmatter(path)
            names.append(fields.get("name"))
            self.assertEqual(fields.get("kind"), "local")
            self.assertTrue(fields.get("description"), path)
            self.assertIn("tools", fields, path)
            self.assertTrue(body.strip(), path)
        self.assertEqual(len(names), len(set(names)))
        self.assertEqual(set(names), {"planner", "task-router", "researcher", "implementer", "reviewer", "qa", "security-auditor", "context-auditor"})

    def test_gemini_read_only_agents_do_not_receive_write_tools(self):
        read_only = {"planner", "task-router", "researcher", "reviewer", "security-auditor", "context-auditor"}
        for path in (GEMINI / "agents").glob("*.md"):
            fields, _ = frontmatter(path)
            if fields.get("name") in read_only:
                tools = fields["tools"]
                self.assertNotIn("write_file", tools, path)
                self.assertNotIn("replace", tools, path)
                self.assertNotIn("run_shell_command", tools, path)


if __name__ == "__main__":
    unittest.main()
