import tempfile
import unittest
from pathlib import Path

from scripts.n001_repository_room_audit import audit


class RepositoryRoomAuditTests(unittest.TestCase):
    def test_inventory_and_python_ast(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "room-a").mkdir()
            (root / "room-a" / "good.py").write_text("VALUE = 1\n", encoding="utf-8")
            (root / "room-a" / "note.txt").write_text("hello\n", encoding="utf-8")
            (root / "room-a" / "note.md").write_text("[local](missing.md)\n", encoding="utf-8")
            result = audit(root)
            self.assertEqual(result["file_count"], 3)
            self.assertEqual(result["extension_counts"][".py"], 1)
            self.assertTrue(any(x["kind"] == "BROKEN_LOCAL_LINK" for x in result["findings"]))
            self.assertTrue(any(x["kind"] == "MULTIFORMAT_FAMILY" for x in result["findings"]))

    def test_invalid_python_is_hold(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "bad.py").write_text("def broken(:\n", encoding="utf-8")
            result = audit(root)
            self.assertTrue(any(
                x["severity"] == "HOLD" and x["kind"] == "PYTHON_SYNTAX_ERROR"
                for x in result["findings"]
            ))

    def test_secret_candidate_is_suppressed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            candidate = "ghp_" + ("A" * 36)
            (root / "sample.txt").write_text(candidate + "\n", encoding="utf-8")
            result = audit(root)
            serialized = str(result)
            self.assertNotIn(candidate, serialized)
            self.assertTrue(any(x["kind"] == "github_token_candidate" for x in result["findings"]))


if __name__ == "__main__":
    unittest.main()
