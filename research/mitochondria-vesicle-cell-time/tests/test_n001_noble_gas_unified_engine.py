import importlib.util, unittest
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"n001_noble_gas_unified_engine.py"
s=importlib.util.spec_from_file_location("n001_ng",P); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class NobleGasTests(unittest.TestCase):
 def test_requires_all_three_bulk_species(self):
  out=[]; m.check_bulk([{"sample_id":"s","timestamp":"2026-12-08T10:00:00Z","basis":"dry","components":{"He":0.1,"N2":0.9}}],{},out)
  self.assertIn("NG_BULK_NOBLE_GAS_MISSING",[x["code"] for x in out])
 def test_calibration_fit_and_provenance(self):
  out=[]; c={g:{"instrument_id":"i","standard_id":"s","calibrated_at":"2026-12-08T10:00:00Z","points":[{"reference":0,"observed":1},{"reference":1,"observed":3},{"reference":2,"observed":5}]} for g in m.GASES}
  m.check_calibrations(c,{},out)
  self.assertFalse([x for x in out if x["severity"]=="HIGH"])
  self.assertAlmostEqual(c["He"]["computed_fit"]["slope"],2)
 def test_isotope_signatures_are_gas_specific(self):
  out=[]; rows=[{"gas":"He","sample_id":"s","method":"MS","instrument_id":"i","standard_id":"air","timestamp":"2026-12-08T10:00:00Z","ratios":{"3He/4He":1.4e-6},"mass_bias_correction_applied":True,"blank_correction_applied":True,"interference_correction_applied":True,"reference_composition":"air"}]
  m.check_isotopes(rows,out)
  self.assertFalse([x for x in out if x["severity"]=="HIGH"])
 def test_inventory_uses_z_and_is_net_only(self):
  rows=[]
  for t,p in [("2026-12-08T10:00:00Z",100000),("2026-12-08T10:01:00Z",110000)]:
   rows.append({"timestamp":t,"sample_id":"s","total_pressure_pa":p,"pressure_basis":"absolute","headspace_volume_m3":1,"temperature_k":300,"compressibility_factor":1,"mole_fractions":{"He":0.01,"Ne":0.001,"Ar":0.009}})
  out=[]; d=m.derive_inventory(rows,out)
  self.assertEqual(len(d),3)
  self.assertTrue(all("NOT_GROSS_SOURCE_OR_SINK" in x["interpretation"] for x in d))
 def test_recovery_efficiency_separate_from_purity(self):
  out=[]; rows=[{"gas":"He","sample_id":"s","system_boundary_defined":True,"all_species_streams_accounted":True,"feed_species_mol":100,"product_species_mol":80,"tail_species_mol":15,"measured_loss_species_mol":3,"species_accumulation_mol":2,"tolerance_mol":0.01,"product_mole_fraction":0.999}]
  d=m.check_recovery(rows,out)
  self.assertAlmostEqual(d[0]["recovery_fraction"],0.8)
  self.assertAlmostEqual(d[0]["product_purity_mole_fraction"],0.999)
  self.assertIn("NOT_ENERGY_EFFICIENCY",d[0]["interpretation"])
 def test_recovery_balance_residual_detected(self):
  out=[]; rows=[{"gas":"Ar","system_boundary_defined":True,"all_species_streams_accounted":True,"feed_species_mol":100,"product_species_mol":90,"tail_species_mol":5,"measured_loss_species_mol":0,"species_accumulation_mol":0,"tolerance_mol":0.1,"product_mole_fraction":0.99}]
  m.check_recovery(rows,out)
  self.assertIn("NG_RECOVERY_BALANCE_RESIDUAL",[x["code"] for x in out])
 def test_explicit_upstream_skip_is_a_warning_not_silent(self):
  d={"run_upstream_validation":False,"noble_gases":{"bulk_composition":[],"isotope_signature":[],"inventory_timeseries":[],"recovery_performance":[]}}
  r=m.validate(d)
  self.assertEqual(r["status"],"HOLD")
  self.assertIn("NG_UPSTREAM_NOT_RUN",[x["code"] for x in r["issues"]])
if __name__=="__main__": unittest.main()
