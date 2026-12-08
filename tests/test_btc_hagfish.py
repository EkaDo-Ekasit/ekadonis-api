"""Tests for the offline NEBULA BTC HAGFISH metadata contract."""
import unittest

from scripts.validate_btc_hagfish import validate, load


class TestBtcHagfish(unittest.TestCase):
    def test_canonical_metadata_contract(self):
        self.assertEqual(validate(), [])

    def test_user_concept_is_preserved_without_redefinition(self):
        manifest = load("NEBULA_BTC_HAGFISH_001.json")
        self.assertEqual(manifest["user_concept"], "BTC is My E")
        self.assertIn("not redefined", manifest["interpretation"])

    def test_market_snapshot_is_venue_scoped(self):
        snapshot = load("BTC_MARKET_OBSERVATION_2026-12-09.json")
        self.assertEqual(snapshot["venue"], "Binance")
        self.assertEqual(snapshot["symbol"], "BTCUSDT")
        self.assertEqual(snapshot["quote_asset"], "USDT")
        self.assertFalse(snapshot["trade_or_order_placed"])

    def test_fixtures_are_not_live_measurements(self):
        fixtures = load("BTC_SYNTHETIC_TEST_FIXTURES.json")
        self.assertTrue(fixtures["synthetic"])
        self.assertTrue(fixtures["not_measurements"])
        self.assertTrue(fixtures["not_live_chain_data"])

    def test_room_routing_is_metadata_only(self):
        routing = load("NEBULA_BTC_ROOM_ROUTING.json")
        self.assertEqual(routing["routing_type"], "METADATA_ONLY")
        self.assertEqual(len(routing["project_rooms"]), 6)
        self.assertEqual(len(routing["atlas_rooms"]), 6)
        self.assertEqual(routing["direct_writes_to_M01_M06"], "NOT_PERFORMED")


if __name__ == "__main__":
    unittest.main()
