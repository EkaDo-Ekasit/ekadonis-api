import importlib.util, unittest
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"n001_argon_data_validation.py"
s=importlib.util.spec_from_file_location("n001_ar",P); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class ArgonTests(unittest.TestCase):
 def test_composition_requires_argon(self):
  o=[]; m.check_composition([{"basis":"dry","components":{"N2":1.0}}],{},o)
  self.assertIn("AR_COMPONENT_MISSING",[x["code"] for x in o])
 def test_calibration_required(self):
  o=[]; m.check_calibration({},o,{})
  self.assertIn("AR_CALIBRATION_MISSING",[x["code"] for x in o])
 def test_inventory_is_net_not_gross(self):
  rows=[{"timestamp":"2026-12-08T10:00:00Z","system_id":"s","ar_mole_fraction":.01,"total_pressure_pa":101325,"pressure_basis":"absolute","headspace_volume_m3":.01,"temperature_k":298.15},{"timestamp":"2026-12-08T10:01:00Z","system_id":"s","ar_mole_fraction":.02,"total_pressure_pa":101325,"pressure_basis":"absolute","headspace_volume_m3":.01,"temperature_k":298.15}]
  o=[]; r=m.derive_inventory(rows,o); self.assertEqual(len(r),1); self.assertIn("NOT_GROSS",r[0]["interpretation"])
 def test_balance_residual(self):
  o=[]; m.check_balance([{"system_boundary_defined":True,"all_argon_streams_accounted":True,"argon_in_mol":2,"argon_out_mol":1,"argon_accumulation_mol":0,"tolerance_mol":.1}],o)
  self.assertIn("AR_BALANCE_RESIDUAL_HIGH",[x["code"] for x in o])
 def test_isotope_corrections_tracked(self):
  o=[]; m.check_isotopes([{"sample_id":"s","method":"MS","instrument_id":"i","timestamp":"2026-12-08T10:00:00Z","standard_id":"std","ratios":{"40Ar/36Ar":295.5}}],o)
  self.assertIn("AR_MASS_BIAS_CORRECTION_UNCONFIRMED",[x["code"] for x in o])
if __name__=="__main__": unittest.main()
