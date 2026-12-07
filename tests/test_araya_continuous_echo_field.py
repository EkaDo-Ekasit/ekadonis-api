# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.703495+07:00; TIMEZONE=Asia/Bangkok
import tempfile
import unittest
from pathlib import Path
from simulator.araya_continuous_echo_field import append_event, field_snapshot, make_echoes, make_event, read_ledger, run_simulation

class ContinuousEchoFieldTests(unittest.TestCase):
    def test_simulation_is_bounded_and_non_executing(self):
        result = run_simulation(3)
        self.assertEqual(result["field"]["event_count"], 9)
        self.assertEqual(result["field"]["node_count"], 6)
        self.assertEqual(result["field"]["echo_event_count"], 6)
        self.assertFalse(result["field"]["execution_authorized"])
        self.assertFalse(result["field"]["external_transmission"])
        self.assertFalse(result["field"]["biological_life_claim"])
        self.assertTrue(result["governance"]["append_only"])

    def test_append_only_and_idempotent(self):
        event = make_event(source_ref="test:source",node_id="N1",event_type="INPUT",summary="sample",timestamp_utc="2026-12-06T00:00:00Z")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "events.jsonl"
            self.assertTrue(append_event(path,event))
            self.assertFalse(append_event(path,event))
            self.assertEqual(len(read_ledger(path)),1)
            self.assertEqual(len(path.read_text(encoding="utf-8").splitlines()),1)

    def test_conflicting_duplicate_id_fails_closed(self):
        first = make_event(source_ref="test:source",node_id="N1",event_type="INPUT",summary="one",timestamp_utc="2026-12-06T00:00:00Z",event_id="fixed-id")
        second = make_event(source_ref="test:source",node_id="N1",event_type="INPUT",summary="two",timestamp_utc="2026-12-06T00:00:00Z",event_id="fixed-id")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "events.jsonl"
            append_event(path,first)
            with self.assertRaises(ValueError):
                append_event(path,second)

    def test_echo_uses_explicit_edges_and_parent_lineage(self):
        source = make_event(source_ref="test:source",node_id="A",event_type="INPUT",summary="source",timestamp_utc="2026-12-06T00:00:00Z")
        echoes = make_echoes(source,{"A":["B","A"]},max_hops=1)
        self.assertEqual(len(echoes),1)
        self.assertEqual(echoes[0]["node_id"],"B")
        self.assertEqual(echoes[0]["parent_event_ids"],[source["event_id"]])
        self.assertEqual(make_echoes(echoes[0],{"B":["C"]},max_hops=1),[])

    def test_density_is_descriptive_and_evidence_separate(self):
        result = run_simulation(1)
        snapshot = field_snapshot(result["records"],{"ARS-ROOT-01":["ARS-MEM-01"]})
        self.assertEqual(snapshot["data_density"],1.0)
        self.assertEqual(snapshot["evidence_counts"]["UNVERIFIED"],3)

if __name__ == "__main__":
    unittest.main()
