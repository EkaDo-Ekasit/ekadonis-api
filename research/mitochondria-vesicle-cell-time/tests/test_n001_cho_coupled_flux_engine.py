import importlib.util, unittest
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"n001_cho_coupled_flux_engine.py"
s=importlib.util.spec_from_file_location("n001_cho",P); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class CHOTests(unittest.TestCase):
 def test_paired_gross_fluxes_produce_net_diagnostics(self):
  rows=[]
  for typ,val,species in [("co2_gross_fixation",10,"CO2"),("co2_respiration",3,"CO2"),("co2_photorespiration",1,"CO2"),("o2_gross_evolution",12,"O2"),("o2_gross_uptake",2,"O2"),("h2_gross_production",4,"H2"),("h2_gross_uptake",1,"H2")]:
   rows.append({"timestamp":"2026-12-08T10:00:00Z","sample_id":"s","window_id":"w","compartment_id":"stroma","flux_type":typ,"species":species,"value":val,"unit":"umol_m2_s","method":"direct","interval_seconds":60,"gross_or_net":"gross"})
  out=[]; d=m.check_fluxes(rows,{"stroma"},out)
  got={x["derived_quantity"]:x["value"] for x in d}
  self.assertEqual(got["net_co2_assimilation_after_respiration_and_photorespiration"],6); self.assertEqual(got["net_o2_evolution"],10); self.assertEqual(got["net_h2_production"],3)
 def test_hplus_is_not_h2(self):
  out=[]; m.check_protons([{"hplus_mol_s":1e-6,"from_compartment":"lumen","to_compartment":"stroma","method":"electrode","converted_to_h2":True}],out)
  self.assertIn("CHO_HPLUS_H2_CONFLATION",[x["code"] for x in out])
 def test_human_photosynthesis_firewall(self):
  out=[]; m.check_context({"organism":"Homo sapiens","system_type":"human_cell","photosynthesis_capable":True,"pathway_scope":"OXYGENIC_PHOTOSYNTHESIS"},out)
  self.assertIn("CHO_SPECIES_FIREWALL",[x["code"] for x in out]); self.assertIn("CHO_PATHWAY_SPECIES_MISMATCH",[x["code"] for x in out])
 def test_compartment_inventory_is_net_pool_change(self):
  rows=[]
  for t,c in [("2026-12-08T10:00:00Z",1),("2026-12-08T10:01:00Z",2)]:
   rows.append({"timestamp":t,"sample_id":"s","compartment_id":"stroma","C_mol_atoms":c,"H_mol_atoms":2,"O_mol_atoms":3})
  out=[]; d=m.check_inventories(rows,{"stroma"},out,{})
  self.assertEqual(len(d),3); self.assertTrue(all("NET_COMPARTMENT_POOL_CHANGE" in x["interpretation"] for x in d))
 def test_calvin_benchmark(self):
  out=[]; m.check_calvin([{"pathway":"CALVIN_BENSON_C3","co2_fixed_mol":3,"atp_consumed_mol":9,"nadph_consumed_mol":6}],out,{})
  self.assertEqual(out,[])
 def test_compartment_balance_residual(self):
  out=[]; m.check_balances([{"compartment_id":"stroma","element":"C","system_boundary_defined":True,"all_streams_accounted":True,"input_mol_atoms":2,"output_mol_atoms":1,"accumulation_mol_atoms":0,"tolerance_mol_atoms":0.1}],{"stroma"},out)
  self.assertIn("CHO_BALANCE_RESIDUAL_HIGH",[x["code"] for x in out])
 def test_transfer_requires_all_atom_counts(self):
  out=[]; m.check_transfers([{"timestamp":"2026-12-08T10:00:00Z","sample_id":"s","window_id":"w","from_compartment":"stroma","to_compartment":"cytosol","transferred_mol_atoms":{"C":1,"H":2}}],{"stroma","cytosol"},out)
  self.assertIn("CHO_TRANSFER_ATOM_COUNTS_INVALID",[x["code"] for x in out])
if __name__=="__main__": unittest.main()
