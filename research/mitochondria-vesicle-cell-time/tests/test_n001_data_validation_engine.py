import importlib.util, unittest
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"n001_data_validation_engine.py"
spec=importlib.util.spec_from_file_location("n001_engine",P)
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
class EngineTests(unittest.TestCase):
 def test_empty_stream_is_hold(self):
  r=mod.validate({"o2_flux":[],"co2_flux":[],"oxygen_isotopes":[],"calibrations":{},"mass_balance":[]})
  self.assertEqual(r["status"],"HOLD")
 def test_duplicate_timestamp(self):
  rows=[{"timestamp":"2026-12-08T10:00:00+07:00","sample_id":"x","value":1},{"timestamp":"2026-12-08T10:00:00+07:00","sample_id":"x","value":2}]
  out=[]; mod.check_series(rows,"o2_flux",out)
  self.assertIn("TIMESTAMP_DUPLICATE",[x["code"] for x in out])
 def test_linear_fit(self):
  slope,intercept,r2=mod.fit_linear([{"reference":0,"observed":1},{"reference":1,"observed":3},{"reference":2,"observed":5}])
  self.assertAlmostEqual(slope,2); self.assertAlmostEqual(intercept,1); self.assertAlmostEqual(r2,1)
 def test_solve_identity(self):
  self.assertEqual(mod.solve3([[1,0,0],[0,1,0],[0,0,1]],[1,2,3]),[1,2,3])
 def test_mass_boundary_hold(self):
  out=[]; mod.check_mass_balance([{"system_boundary_defined":False}],out)
  self.assertEqual(out[0]["code"],"MASS_BOUNDARY_UNDEFINED")
if __name__=="__main__": unittest.main()
