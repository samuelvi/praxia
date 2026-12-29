"""Protect the catalog guarantees and the links created in other projects. No dependencies."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ToolsTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        base = Path(temporary.name).resolve()
        self.source = base / "praxia"
        # `resources` may link back to a development checkout.
        shutil.copytree(ROOT, self.source,
                        ignore=shutil.ignore_patterns(".git", ".tmp", ".work", "__pycache__", "resources"))
        self.project = base / "project"
        self.project.mkdir()

    def run_tool(self, script, *arguments):
        return subprocess.run([sys.executable, "-B", str(self.source / "scripts" / script), *map(str, arguments)],
                              capture_output=True, text=True)

    def edit(self, path, transform):
        target = self.source / path
        target.write_text(transform(target.read_text(encoding="utf-8")), encoding="utf-8")

    def assert_rejected(self, result, message):
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn(message, result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def project_links(self):
        return {path.relative_to(self.project).as_posix()
                for path in self.project.rglob("*") if path.is_symlink()}


class CatalogTest(ToolsTest):
    def test_distribution_is_consistent(self):
        result = self.run_tool("catalog.py", "--check")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_rejects_a_mode_with_weaker_credential_rules(self):
        def drop_first_rule(text):
            return "\n".join(line for line in text.split("\n") if not line.startswith("- Never request secrets"))

        self.edit("skills/praxia-develop-low/SKILL.md", drop_first_rule)
        self.assert_rejected(self.run_tool("catalog.py", "--check"), "credential protection")

    def test_rejects_modes_without_credential_rules(self):
        for mode in ("low", "mid", "high"):
            self.edit(f"skills/praxia-develop-{mode}/SKILL.md",
                      lambda text: text.replace("**Mandatory credential protection", "**Advice"))
        self.assert_rejected(self.run_tool("catalog.py", "--check"), "credential protection")

    def test_rejects_broken_links(self):
        cases = {
            "with a title": ("references/review.md", '\n[a](missing.md "Title")\n'),
            "in an example": ("examples/broken.md", "# Example\n\n[a](missing.md)\n"),
        }
        for name, (path, content) in cases.items():
            with self.subTest(name):
                target = self.source / path
                original = target.read_text(encoding="utf-8") if target.exists() else None
                target.write_text((original or "") + content, encoding="utf-8")
                self.assert_rejected(self.run_tool("catalog.py"), "broken link missing.md")
                if original is None:
                    target.unlink()
                else:
                    target.write_text(original, encoding="utf-8")


class LinkTest(ToolsTest):
    def test_links_and_unlinks_only_its_own_files(self):
        own = self.project / ".claude/skills/own/SKILL.md"
        own.parent.mkdir(parents=True)
        own.write_text("own", encoding="utf-8")
        options = (self.project, "--client", "both", "--skill", "praxia-setup", "--agents")

        self.assertEqual(self.run_tool("link.py", "link", *options).returncode, 0)
        self.assertTrue(all((self.project / link).exists() for link in self.project_links()))
        self.assertEqual(self.run_tool("link.py", "check", *options).returncode, 0)

        result = self.run_tool("link.py", "unlink", *options)
        self.assertEqual((result.returncode, result.stderr), (0, ""))
        self.assertEqual(self.project_links(), set())
        self.assertEqual(own.read_text(encoding="utf-8"), "own")

    def test_unlink_reports_links_left_for_the_selected_client(self):
        self.run_tool("link.py", "link", self.project, "--client", "both", "--skill", "praxia-setup")
        result = self.run_tool("link.py", "unlink", self.project, "--client", "claude")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(".claude/skills/praxia-setup", result.stderr)
        self.assertNotIn(".opencode", result.stderr)

    def test_occupied_target_prevents_every_change(self):
        occupied = self.project / ".opencode/commands/praxia-develop-high.md"
        occupied.parent.mkdir(parents=True)
        occupied.write_text("own", encoding="utf-8")
        self.assert_rejected(self.run_tool("link.py", "link", self.project, "--client", "both"), "Will not overwrite")
        self.assertEqual(self.project_links(), set())

    def test_missing_project_is_a_usage_error(self):
        result = self.run_tool("link.py", "link", self.project / "missing", "--client", "both")
        self.assert_rejected(result, "existing project directory")


if __name__ == "__main__":
    unittest.main()
