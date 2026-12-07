# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.705920+07:00; TIMEZONE=Asia/Bangkok
import unittest
from simulator.araya_klotho import assess

class KlothoTests(unittest.TestCase):
    def test_verified_records_have_no_alert(self):
        result = assess([{"memory_id": "m1", "evidence_status": "VERIFIED"}])
        self.assertEqual(result["alerts"], [])
        self.assertFalse(result["execution_authorized"])

    def test_unverified_load_is_flagged(self):
        result = assess([
            {"memory_id": "m1", "evidence_status": "USER_PROVIDED"},
            {"memory_id": "m2", "evidence_status": "UNVERIFIED"},
        ], max_unverified_ratio=0.5)
        self.assertEqual(result["unverified_count"], 2)
        self.assertIn("UNVERIFIED_LOAD", [x["code"] for x in result["alerts"]])

    def test_duplicate_and_missing_ids_are_flagged(self):
        result = assess([{"memory_id": "same"}, {"memory_id": "same"}, {}])
        codes = [x["code"] for x in result["alerts"]]
        self.assertIn("DUPLICATE_ID", codes)
        self.assertIn("MISSING_ID", codes)

    def test_source_records_are_not_mutated(self):
        rows = [{"memory_id": "m1", "evidence_status": "VERIFIED"}]
        before = [dict(x) for x in rows]
        result = assess(rows)
        self.assertEqual(rows, before)
        self.assertFalse(result["source_records_mutated"])
        self.assertEqual(result["deletions"], 0)

    def test_rejects_invalid_threshold(self):
        with self.assertRaises(ValueError): assess([], max_unverified_ratio=1.1)

if __name__ == "__main__": unittest.main()
