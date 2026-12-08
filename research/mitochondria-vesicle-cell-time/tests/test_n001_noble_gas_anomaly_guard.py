import json, unittest, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from n001_noble_gas_anomaly_guard import validate_anomaly_suite

class NobleGasAnomalySuiteTests(unittest.TestCase):
    def test_all_injected_anomalies_are_detected(self):
        p=Path(__file__).resolve().parents[1]/"NOBLE_GAS_ANOMALY_CASES_SYNTHETIC_2026-12-08.json"
        result=validate_anomaly_suite(json.loads(p.read_text(encoding="utf-8")))
        self.assertEqual(result["status"],"PASS")
        self.assertEqual(len(result["results"]),4)
        self.assertTrue(all(x["detected"] for x in result["results"]))

    def test_unified_engine_invokes_anomaly_suite(self):
        import importlib.util
        engine_path=ROOT/"n001_noble_gas_unified_engine.py"
        spec=importlib.util.spec_from_file_location("n001_unified_test",engine_path)
        engine=importlib.util.module_from_spec(spec); spec.loader.exec_module(engine)
        suite=json.loads((ROOT/"NOBLE_GAS_ANOMALY_CASES_SYNTHETIC_2026-12-08.json").read_text(encoding="utf-8"))
        result=engine.validate({"run_upstream_validation":False,"calibrations":{},
            "noble_gases":{"bulk_composition":[],"isotope_signature":[],
            "inventory_timeseries":[],"recovery_performance":[]},"anomaly_suite":suite})
        self.assertEqual(result["anomaly_suite"]["status"],"PASS")
        codes=[x["code"] for x in result["issues"]]
        self.assertIn("NG_ISOTOPE_INTERFERENCE_UNRESOLVED",codes)
        self.assertIn("NG_CALIBRATION_DRIFT_DETECTED",codes)
        self.assertIn("NG_INVENTORY_BALANCE_RESIDUAL",codes)
        self.assertIn("NG_RECOVERY_BALANCE_FAILURE",codes)

    def test_clean_controls_do_not_raise_anomaly(self):
        from n001_noble_gas_anomaly_guard import (
            check_isotope_interference, check_calibration_drift,
            check_inventory_balance, check_recovery_balance)
        self.assertEqual(check_isotope_interference({
            "gas":"He","interference_assessment_complete":True}),[])
        self.assertEqual(check_calibration_drift({
            "qc_sequence":[{"position":1,"reference":1,"observed":1.001},
                           {"position":2,"reference":2,"observed":2.001},
                           {"position":3,"reference":3,"observed":3.001}],
            "max_abs_drift_per_position":0.001}),[])
        self.assertEqual(check_inventory_balance({
            "boundary_defined":True,"all_streams_accounted":True,
            "measured_inflow_mol":10,"measured_outflow_mol":7,
            "measured_accumulation_mol":3,"tolerance_mol":0.01}),[])
        self.assertEqual(check_recovery_balance({
            "boundary_defined":True,"all_streams_accounted":True,
            "feed_species_mol":100,"product_species_mol":80,
            "tail_species_mol":15,"measured_loss_species_mol":3,
            "accumulation_mol":2,"tolerance_mol":0.01}),[])

if __name__=="__main__": unittest.main()
