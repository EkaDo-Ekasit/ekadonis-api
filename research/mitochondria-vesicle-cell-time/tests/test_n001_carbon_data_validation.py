import importlib.util, unittest
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"n001_carbon_data_validation.py"
s=importlib.util.spec_from_file_location("n001_carbon",P); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class CarbonTests(unittest.TestCase):
 def test_gross_and_net_are_distinguished(self):
  out=[]; m.check_carbon_flux([{"timestamp":"2026-12-08T10:00:00Z","sample_id":"s","flux_type":"gross_fixation","value":2,"unit":"umol_C_m2_s","method":"IRGA","calibration_id":"cal","carbon_basis":"umol_C","gross_or_net":"net","calibration_status":"valid"}],out,{})
  self.assertIn("C_GROSS_NET_MISMATCH",[x["code"] for x in out])
 def test_carbon_inventory_reports_net_not_gross(self):
  rows=[{"timestamp":"2026-12-08T10:00:00Z","system_id":"x","carbon_inventory_mol_atoms":1,"carbon_basis":"mol_C_atoms"},{"timestamp":"2026-12-08T10:01:00Z","system_id":"x","carbon_inventory_mol_atoms":2,"carbon_basis":"mol_C_atoms"}]
  out=[]; d=m.check_inventory(rows,out,{})
  self.assertEqual(len(d),1); self.assertIn("NOT_GROSS",d[0]["interpretation"])
 def test_calibration_fit_and_traceability(self):
  out=[]; ids=m.check_carbon_calibrations([{"calibration_id":"cal1","instrument_id":"ea-irms","method":"EA-IRMS","standard_id":"IAEA-603","calibrated_at":"2026-12-08T10:00:00Z","points":[{"reference":0,"observed":1},{"reference":1,"observed":3},{"reference":2,"observed":5}]}],out,{})
  self.assertIn("cal1",ids); self.assertEqual(out,[])
 def test_13c_requires_baseline(self):
  out=[]; m.check_isotopes([{"sample_id":"s","timestamp":"2026-12-08T10:00:00Z","method":"IRMS","instrument_id":"i","reference_material":"std","tracer_species":"13CO2","atom_fraction_13C":0.02}],out)
  self.assertIn("C13_BASELINE_MISSING",[x["code"] for x in out])
 def test_carbon_balance_residual(self):
  out=[]; m.check_mass_balance([{"system_boundary_defined":True,"all_carbon_streams_accounted":True,"carbon_in_mol_atoms":2,"carbon_out_mol_atoms":1,"carbon_accumulation_mol_atoms":0,"tolerance_mol_atoms":0.1}],out)
  self.assertIn("C_BALANCE_RESIDUAL_HIGH",[x["code"] for x in out])
 def test_removal_is_not_verified_credit(self):
  out=[]; d=m.check_removal([{"project_id":"p","system_boundary_defined":True,"baseline_method":"baseline-v1","gross_co2_removed_t":10,"lifecycle_emissions_co2e_t":2,"leakage_co2e_t":1,"storage_pathway":"mineral","monitoring_plan":"plan","permanence_monitoring_confirmed":False}],out)
  self.assertEqual(d[0]["net_removal_claim_candidate_co2e_t"],7)
  self.assertEqual(d[0]["status"],"ACCOUNTING_CANDIDATE_NOT_VERIFIED_CREDIT")
 def test_missing_carbon_mass_balance_is_hold(self):
  out=[]; m.check_mass_balance([],out)
  self.assertIn("C_MASS_BALANCE_MISSING",[x["code"] for x in out])
if __name__=="__main__": unittest.main()
