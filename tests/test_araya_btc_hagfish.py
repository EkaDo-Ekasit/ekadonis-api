# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.701826+07:00; TIMEZONE=Asia/Bangkok
import unittest

from simulator.araya_btc_hagfish import BtcHagfish, MAX_PROTOCOL_SUPPLY_BTC


def sample(event_id="block-1", event_type="BLOCK"):
    return {
        "event_id": event_id,
        "event_type": event_type,
        "source_id": "TEST_FIXTURE",
        "observed_at_utc": "2026-12-06T07:00:00Z",
        "payload": {"height": 1, "hash": "example-only"},
    }


class TestBtcHagfish(unittest.TestCase):
    def test_ingest_and_report(self):
        ledger = BtcHagfish()
        ledger.ingest(sample())
        report = ledger.report()
        self.assertEqual(report["events_total"], 1)
        self.assertEqual(report["events_by_type"]["BLOCK"], 1)
        self.assertFalse(report["asset_transfer"])
        self.assertFalse(report["btc_ownership_claim"])
        self.assertEqual(MAX_PROTOCOL_SUPPLY_BTC, 21_000_000)

    def test_duplicate_rejected_without_erasing(self):
        ledger = BtcHagfish()
        ledger.ingest(sample())
        with self.assertRaises(ValueError):
            ledger.ingest(sample())
        self.assertEqual(ledger.report()["events_total"], 1)

    def test_unknown_type_rejected(self):
        with self.assertRaises(ValueError):
            BtcHagfish().ingest(sample(event_type="SPEND"))

    def test_no_asset_transfer_or_ownership_claim(self):
        record = sample()
        record["asset_transfer"] = True
        with self.assertRaises(ValueError):
            BtcHagfish().ingest(record)

    def test_permission_hold_rejected(self):
        record = sample()
        record["permission_status"] = "HOLD"
        with self.assertRaises(PermissionError):
            BtcHagfish().ingest(record)

    def test_timezone_required(self):
        record = sample()
        record["observed_at_utc"] = "2026-12-06T07:00:00"
        with self.assertRaises(ValueError):
            BtcHagfish().ingest(record)

    def test_bounded_ingestion(self):
        ledger = BtcHagfish(max_events=1)
        ledger.ingest(sample())
        with self.assertRaises(OverflowError):
            ledger.ingest(sample("block-2"))


if __name__ == "__main__":
    unittest.main()
