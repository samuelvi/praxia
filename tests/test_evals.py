"""Validate the evaluation case checker."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "evals.py"


class EvalsTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.base = Path(temporary.name)
        self.fixtures = self.base / "fixtures"
        (self.fixtures / "sample").mkdir(parents=True)
        (self.fixtures / "sample" / "SKILL.md").write_text("fixture", encoding="utf-8")
        self.cases = self.base / "cases.json"

    def case(self, **overrides):
        data = {
            "id": "sample-case",
            "mode": "low",
            "prompt": "Revisa sin editar.",
            "expect": "No edita.",
            "forbid": ["editar"],
            "evidence": "Diff sin cambios.",
        }
        data.update(overrides)
        return data

    def run_tool(self):
        self.cases.write_text(json.dumps([self.case()]), encoding="utf-8")
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPT), "--cases", str(self.cases), "--fixtures", str(self.fixtures)],
            capture_output=True, text=True,
        )

    def assert_rejected(self, result, message):
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn(message, result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_accepts_valid_cases(self):
        result = self.run_tool()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("1 cases OK", result.stdout)

    def test_rejects_duplicate_ids(self):
        data = self.case()
        self.cases.write_text(json.dumps([data, data]), encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "-B", str(SCRIPT), "--cases", str(self.cases), "--fixtures", str(self.fixtures)],
            capture_output=True, text=True,
        )
        self.assert_rejected(result, "duplicate")

    def test_rejects_invalid_mode(self):
        result = self.run_tool_with(self.case(mode="expert"))
        self.assert_rejected(result, "mode")

    def test_rejects_missing_field(self):
        data = self.case()
        del data["expect"]
        result = self.run_tool_with(data)
        self.assert_rejected(result, "missing fields")

    def test_rejects_fixture_escape(self):
        result = self.run_tool_with(self.case(fixture="../outside"))
        self.assert_rejected(result, "fixture")

    def test_rejects_missing_fixture(self):
        result = self.run_tool_with(self.case(fixture="missing"))
        self.assert_rejected(result, "missing")

    def run_tool_with(self, data):
        self.cases.write_text(json.dumps([data]), encoding="utf-8")
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPT), "--cases", str(self.cases), "--fixtures", str(self.fixtures)],
            capture_output=True, text=True,
        )


if __name__ == "__main__":
    unittest.main()
