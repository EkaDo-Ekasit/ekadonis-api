# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.707423+07:00; TIMEZONE=Asia/Bangkok
import unittest
from dataclasses import replace
from src.araya_sim import ArayaSimulation, Coordinates4D

class ArayaSimulationTests(unittest.TestCase):
    def setUp(self):
        self.app = ArayaSimulation()
        self.app.register_cell("TC-HOME", "ROOT")
        self.app.register_cell("TC-SENSOR-001", "SENSOR", "TC-HOME")
    def add_permitted_observation(self):
        return self.app.add_observation("OBS-001", "TC-SENSOR-001", "MANUAL-TEST-01",
            "  echo   test  ", coordinates=Coordinates4D(x=1.0,y=2.0,z=3.0,
            t="2026-12-06T00:00:00Z"), permission_granted=True)
    def test_parent_lineage_generation(self):
        self.assertEqual(self.app.cells["TC-SENSOR-001"].generation, 1)
    def test_duplicate_cell_is_rejected(self):
        with self.assertRaises(ValueError): self.app.register_cell("TC-HOME", "ROOT")
    def test_unknown_parent_is_rejected(self):
        with self.assertRaises(ValueError): self.app.register_cell("ORPHAN", parent_cell_id="MISSING")
    def test_permission_gate_blocks_echo(self):
        self.app.add_observation("OBS-HOLD","TC-HOME","UNKNOWN","payload")
        with self.assertRaises(PermissionError): self.app.create_echo("OBS-HOLD")
    def test_echo_normalizes_whitespace_and_hashes(self):
        self.add_permitted_observation()
        echo=self.app.create_echo("OBS-001")
        self.assertEqual(echo.normalized_payload,"echo test")
        self.assertEqual(len(echo.payload_sha256),64)
    def test_ripple_requires_local_human_approval(self):
        self.add_permitted_observation()
        envelope=self.app.create_ripple("OBS-001","TEST-DEST")
        self.assertTrue(self.app.verify_ripple(envelope))
        with self.assertRaises(PermissionError): self.app.receive_ripple(envelope)
    def test_ripple_records_only_local_instance(self):
        self.add_permitted_observation()
        envelope=self.app.create_ripple("OBS-001","TEST-DEST")
        instance=self.app.receive_ripple(envelope,local_human_approval=True)
        self.assertEqual(instance["status"],"LOCAL_INSTANCE_RECORD")
        self.assertFalse(instance["execution_authorized"])
    def test_modified_ripple_fails_integrity(self):
        self.add_permitted_observation()
        envelope=self.app.create_ripple("OBS-001","TEST-DEST")
        altered=replace(envelope,payload_reference="tampered")
        self.assertFalse(self.app.verify_ripple(altered))
    def test_ledger_chain_verifies(self):
        self.add_permitted_observation()
        self.app.create_echo("OBS-001")
        self.assertTrue(self.app.ledger.verify())

if __name__ == "__main__":
    unittest.main()
