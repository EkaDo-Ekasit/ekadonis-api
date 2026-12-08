import importlib.util, unittest
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"n001_hydrogen_data_validation.py"
spec=importlib.util.spec_from_file_location("n001_h2",P)
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
class HydrogenEngineTests(unittest.TestCase):
 def test_hydrogenase_gene_does_not_equal_flux(self):
  out=[]; mod._hydrogenase([{"sample_id":"s","organism_or_strain":"x","evidence_level":"gene","method":"annotation","timestamp":"2026-12-08T10:00:00Z"}],out)
  self.assertIn("HYDROGENASE_MOLECULAR_NOT_FLUX",[x["code"] for x in out])
 def test_net_inventory_not_gross(self):
  rows=[{"timestamp":"2026-12-08T10:00:00Z","system_id":"a","h2_mole_fraction":0.1,"total_pressure_pa":101325,"pressure_basis":"absolute","headspace_volume_m3":0.001,"temperature_k":298.15},
        {"timestamp":"2026-12-08T10:01:00Z","system_id":"a","h2_mole_fraction":0.2,"total_pressure_pa":101325,"pressure_basis":"absolute","headspace_volume_m3":0.001,"temperature_k":298.15}]
  out=[]; d=mod._h2_inventory_flux(rows,{},out)
  self.assertEqual(len(d),1); self.assertIn("NOT_GROSS",d[0]["interpretation"])
 def test_hydrogen_atom_residual(self):
  out=[]; mod._h_balance([{"system_boundary_defined":True,"all_hydrogen_fluxes_accounted":True,"hydrogen_in_mol_atoms":2,"hydrogen_out_mol_atoms":1,"hydrogen_accumulation_mol_atoms":0,"hydrogen_tolerance_mol_atoms":0.1}],out)
  self.assertIn("H_ATOM_RESIDUAL_HIGH",[x["code"] for x in out])
 def test_missing_h2_calibration_is_hold(self):
  data={"o2_flux":[],"co2_flux":[],"oxygen_isotopes":[],"calibrations":{},"mass_balance":[],"hydrogen":{}}
  r=mod.validate(data)
  self.assertIn("H2_CALIBRATION_MISSING",[x["code"] for x in r["issues"]])
 def test_missing_hydrogenase_evidence_is_high(self):
  out=[]; mod._hydrogenase([],out)
  self.assertEqual(out[0]["severity"],"HIGH")
 def test_missing_gas_composition_holds(self):
  out=[]; mod._gas_composition([{"components":{"N2":0.9},"basis":"dry"}],{},out)
  self.assertIn("GAS_H2_COMPONENT_MISSING",[x["code"] for x in out])
if __name__=="__main__": unittest.main()
