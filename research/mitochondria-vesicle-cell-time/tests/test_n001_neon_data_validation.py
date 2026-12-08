import importlib.util, unittest
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"n001_neon_data_validation.py"
s=importlib.util.spec_from_file_location("n001_neon",P); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class NeonTests(unittest.TestCase):
 def test_requires_ne_component(self):
  out=[]; m.check_composition([{"basis":"dry","components":{"N2":0.8,"O2":0.2}}],{},out)
  self.assertIn("NE_COMPONENT_MISSING",[x["code"] for x in out])
 def test_requires_calibration(self):
  out=[]; m.check_calibration({},out,{})
  self.assertIn("NE_CALIBRATION_MISSING",[x["code"] for x in out])
 def test_inventory_is_net_not_gross(self):
  rows=[]
  for t,p in [("2026-12-08T10:00:00Z",100000),("2026-12-08T10:01:00Z",110000)]:
   rows.append({"timestamp":t,"sample_id":"s","ne_mole_fraction":0.001,"total_pressure_pa":p,"pressure_basis":"absolute","headspace_volume_m3":1,"temperature_k":300})
  out=[]; d=m.check_inventory(rows,out)
  self.assertEqual(len(d),1); self.assertIn("NOT_GROSS_SOURCE_OR_SINK",d[0]["interpretation"])
 def test_isotope_ratios_require_both_stable_pairs(self):
  out=[]; m.check_isotopes([{"sample_id":"s","method":"MS","instrument_id":"i","timestamp":"2026-12-08T10:00:00Z","standard_id":"std","ratios":{"20Ne/22Ne":9.78}}],out)
  self.assertIn("NE_STABLE_ISOTOPE_SET_INCOMPLETE",[x["code"] for x in out])
 def test_balance_residual(self):
  out=[]; m.check_balance([{"system_boundary_defined":True,"all_neon_streams_accounted":True,"neon_in_mol":2,"neon_out_mol":1,"neon_accumulation_mol":0,"tolerance_mol":0.1}],out)
  self.assertIn("NE_BALANCE_RESIDUAL_HIGH",[x["code"] for x in out])
 def test_isotope_corrections_are_documented(self):
  out=[]; m.check_isotopes([{"sample_id":"s","method":"MS","instrument_id":"i","timestamp":"2026-12-08T10:00:00Z","standard_id":"std","ratios":{"20Ne/21Ne":335,"20Ne/22Ne":9.78}}],out)
  codes={x["code"] for x in out}; self.assertIn("NE_MASS_BIAS_UNCONFIRMED",codes); self.assertIn("NE_BLANK_CORRECTION_UNCONFIRMED",codes)
if __name__=="__main__": unittest.main()
