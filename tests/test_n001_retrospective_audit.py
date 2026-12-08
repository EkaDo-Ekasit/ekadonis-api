import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "n001_retrospective_audit", ROOT / "tools/retrospective_integrity_audit.py"
)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class RetrospectiveAuditTests(unittest.TestCase):
    def test_required_files_exist(self):
        missing = [item for item in MODULE.REQUIRED if not (ROOT / item).is_file()]
        self.assertEqual(missing, [])

    def test_hold_and_versionless_invariants(self):
        combined = "\\n".join(MODULE.read(item) for item in MODULE.REQUIRED)
        for token in MODULE.HOLDS:
            self.assertIn(token, combined)
        self.assertIn("NO_VERSION", combined)

    def test_runtime_mismatch_is_detected_without_repair(self):
        self.assertIn('"start": "node index.js"', MODULE.read("package.json"))
        self.assertIn("import sqlite3", MODULE.read("index.js"))

    def test_audit_is_read_only(self):
        report = MODULE.run()
        self.assertFalse(report["execution_authorized"])
        self.assertFalse(report["source_records_mutated"])
        self.assertEqual(report["overall"], "PASS")

if __name__ == "__main__":
    unittest.main()
