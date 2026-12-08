from __future__ import annotations
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from scripts.validate import validate

SOURCE = Path(__file__).resolve().parents[1]

class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        shutil.copy2(SOURCE / "plugin.json", self.root / "plugin.json")
        shutil.copy2(SOURCE / "global-agents-section.md", self.root / "global-agents-section.md")
        target = self.root / "skills" / "codex-chat-handoff"
        target.mkdir(parents=True)
        shutil.copy2(SOURCE / "skills" / "codex-chat-handoff" / "SKILL.md", target / "SKILL.md")

    def tearDown(self):
        self.tmp.cleanup()

    def test_valid_package(self):
        self.assertEqual(validate(self.root), [])

    def test_bad_schema(self):
        path = self.root / "plugin.json"
        data = json.loads(path.read_text())
        data["$schema"] = "invalid"
        path.write_text(json.dumps(data))
        self.assertIn("plugin.json: unsupported schema", validate(self.root))

    def test_missing_global_trigger(self):
        (self.root / "global-agents-section.md").unlink()
        self.assertTrue(any(x.startswith("global trigger:") for x in validate(self.root)))

    def test_missing_skill_name(self):
        path = self.root / "skills" / "codex-chat-handoff" / "SKILL.md"
        path.write_text(path.read_text().replace("name: codex-chat-handoff", "name: different", 1))
        self.assertIn("skill: wrong name", validate(self.root))

if __name__ == "__main__":
    unittest.main()
