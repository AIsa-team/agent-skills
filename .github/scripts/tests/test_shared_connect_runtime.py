from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
import sync_shared_rules as sync
import validate_skills as contracts


class SharedConnectRuntimeTests(unittest.TestCase):
    def repository(self, root: Path) -> list[Path]:
        (root / ".github").mkdir()
        (root / ".github/skill-catalog.json").write_text(json.dumps(
            {"categories": {"AIsa-connect": {}, "financial": {}}}))
        (root / "_shared").mkdir()
        (root / "_shared/connect-runtime.md").write_text("Canonical runtime\n")
        skills = [root / "AIsa-connect/old", root / "AIsa-connect/new"]
        for skill in [*skills, root / "financial/example"]:
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text("# Example\n")
        return skills

    def test_check_is_read_only_and_sync_repairs_missing_and_stale_copies(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            first, second = self.repository(root)
            (first / "references").mkdir()
            target = first / "references/connect-runtime.md"
            target.write_text("Old runtime\n")
            self.assertEqual(len(sync.sync_connect_runtime(root, check=True)), 2)
            self.assertEqual(target.read_text(), "Old runtime\n")
            self.assertFalse((second / "references").exists())
            sync.sync_connect_runtime(root)
            self.assertEqual(sync.sync_connect_runtime(root, check=True), [])
            for skill in (first, second):
                self.assertEqual(contracts.check_connect_runtime(root, skill), [])
                self.assertEqual((skill / "references/connect-runtime.md").read_bytes(),
                                 (root / "_shared/connect-runtime.md").read_bytes())
            self.assertFalse((root / "financial/example/references").exists())

    def test_validator_rejects_copy_drift_and_changed_canonical_source(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            first, second = self.repository(root)
            sync.sync_connect_runtime(root)
            (first / "references/connect-runtime.md").write_text("Local deviation\n")
            self.assertEqual(contracts.check_connect_runtime(root, first)[0].kind,
                             "connect-runtime-stale")
            (root / "_shared/connect-runtime.md").write_text("Updated runtime\n")
            self.assertEqual(len(sync.sync_connect_runtime(root, check=True)), 2)
            self.assertEqual(contracts.check_connect_runtime(root, second)[0].kind,
                             "connect-runtime-stale")
            sync.sync_connect_runtime(root)
            self.assertEqual(contracts.check_connect_runtime(root, second), [])
            (root / "_shared/connect-runtime.md").unlink()
            self.assertEqual(contracts.check_connect_runtime(root, first)[0].kind,
                             "connect-runtime-source-missing")


if __name__ == "__main__":
    unittest.main()
