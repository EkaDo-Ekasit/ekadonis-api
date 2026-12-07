# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.703186+07:00; TIMEZONE=Asia/Bangkok
import unittest
from simulator.araya_cellular_life_sim import run

class CellularLifeSimulationTests(unittest.TestCase):
    def test_cycles_and_safety(self):
        r=run(2)
        self.assertEqual(r["mode"],"SIMULATION_ONLY")
        self.assertFalse(r["biological_life_claim"])
        self.assertEqual(len(r["cycles"]),2)
        for cycle in r["cycles"]:
            self.assertFalse(cycle["execution_authorized"])
            self.assertFalse(cycle["external_transmission"])
            self.assertEqual(len(cycle["cells"]),6)
    def test_governance(self):
        g=run(1)["governance"]
        self.assertTrue(g["add_more_never_erase"])
        self.assertEqual(g["unknown_source"],"HOLD")
        self.assertFalse(g["external_write_authorized"])

if __name__=="__main__": unittest.main()
