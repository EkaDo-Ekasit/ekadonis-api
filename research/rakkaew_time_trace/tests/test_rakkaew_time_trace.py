import tempfile
import unittest
from pathlib import Path

from research.rakkaew_time_trace.rakkaew_time_trace import (
    create_record, read_ledger, append_record, verify_records,
    simulate_rotations, parse_source_time,
)


class RakkaewTimeTraceTests(unittest.TestCase):
    def record(self, records=None, **overrides):
        values = {
            "source_url": "https://www.rakkaew.org/",
            "source_title": "Official Rakkaew Foundation website",
            "event_title": "Test event",
            "source_time": "2026-09-29T15:11:00+07:00",
            "display_timezone": "Asia/Bangkok",
            "evidence_status": "SOURCE_OBSERVED",
            "permission": "HOLD",
            "time_number": "15:11",
            "note": "test only",
        }
        values.update(overrides)
        return create_record(records or [], **values)

    def test_offset_normalization_and_precision(self):
        raw, precision, utc = parse_source_time("2026-09-29T15:11:00+07:00")
        self.assertEqual(raw, "2026-09-29T15:11:00+07:00")
        self.assertEqual(precision, "DATETIME")
        self.assertEqual(utc, "2026-09-29T08:11:00.000000Z")
        self.assertEqual(parse_source_time("2026-09-29")[1], "DATE")
        self.assertIsNone(parse_source_time("2026-09-29")[2])

    def test_naive_datetime_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_source_time("2026-09-29T15:11:00")

    def test_rotations_are_reversible(self):
        result = simulate_rotations("15:11")
        self.assertEqual(result["rotate_90_plus_6h"], "21:11")
        self.assertEqual(result["rotate_90_plus_6h_reverse"], "15:11")
        self.assertEqual(result["rotate_180_plus_12h"], "03:11")
        self.assertTrue(result["rotate_90_plus_6h_round_trip_pass"])
        self.assertTrue(result["rotate_180_plus_12h_round_trip_pass"])

    def test_chain_append_and_verify(self):
        first = self.record()
        second = self.record([first], event_title="Second event", time_number=None)
        self.assertTrue(verify_records([first, second])[0])
        self.assertEqual(second["sequence"], 2)
        self.assertEqual(second["previous_hash"], first["record_hash"])

    def test_tampering_is_detected(self):
        record = self.record()
        record["event_title"] = "changed"
        self.assertFalse(verify_records([record])[0])

    def test_append_refuses_corrupt_ledger(self):
        record = self.record()
        record["note"] = "tampered"
        with self.assertRaises(ValueError):
            self.record([record])

    def test_file_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "rakkaew.jsonl"
            record = self.record()
            append_record(path, record)
            loaded = read_ledger(path)
            self.assertEqual(loaded, [record])
            self.assertTrue(verify_records(loaded)[0])

    def test_date_only_does_not_invent_time(self):
        record = self.record(source_time="2026-09-29", time_number=None)
        self.assertEqual(record["source_time_precision"], "DATE")
        self.assertIsNone(record["source_time_utc"])


if __name__ == "__main__":
    unittest.main()
