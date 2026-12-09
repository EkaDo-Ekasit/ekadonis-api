#!/usr/bin/env python3
"""Structural and safety-boundary validator for N001 KMnO4 reference."""
import json, sys
from pathlib import Path
PATH=Path(__file__).resolve().parents[1]/"research/compounds/potassium-permanganate/KMNO4_REFERENCE.json"
REQUIRED={
 "NO_KMNO4_SYNTHESIS","NO_PREPARATION_OR_PURIFICATION","NO_REACTION_RECIPES_OR_REAGENT_PAIRINGS",
 "NO_CONCENTRATION_OR_DOSE_INSTRUCTIONS","NO_MIXING_OR_COMPATIBILITY_PROCEDURES",
 "NO_HOME_WATER_TREATMENT_PROTOCOL","NO_EXPOSURE_GENERATION","NO_MEDICAL_OR_NUTRITIONAL_USE",
 "NO_WASTE_DISPOSAL_HOWTO_BEYOND_REGULATORY_REFERRAL"}
def validate(d):
 assert d["record_id"]=="N001-KMNO4-REF-001"
 assert d["identity"]["formula"]=="KMnO4" and d["identity"]["cas_number"]=="7722-64-7"
 assert d["status"]=="REFERENCE_ONLY" and d["mode"]=="SIMULATION_ONLY" and d["version"]=="NO_VERSION"
 assert d["chemistry"]["oxidation_state"].find("+7")>=0
 species={x["formula"] for x in d["species_firewall"]}
 assert {"KMnO4","K+","MnO4−","Mn2+","Mn3+","MnSOD/SOD2"}<=species
 assert d["biology_firewall"]["nutritional_status"].startswith("KMnO4 is not")
 assert "strong oxidizer" in " ".join(d["hazards"]["primary"]).lower()
 assert REQUIRED<=set(d["safety_exclusions"])
 sources=d["source_register"]
 assert len({s["id"] for s in sources})==len(sources)
 for s in sources:
  if s.get("status")!="INTERNAL_CROSS_REFERENCE": assert s["url"].startswith("https://")
 targets={x["target"]:x["status"] for x in d["crosslinks"]}
 assert targets["N001-MN-REF-001"]=="STRUCTURAL_ONLY"
 assert targets["N001-ION-MATRIX-001"]=="STRUCTURAL_ONLY"
 assert targets["N001-MITOCHONDRIAL-REDOX"]=="HOLD_FOR_EVIDENCE"
 return 9
if __name__=="__main__":
 try:
  d=json.loads(PATH.read_text(encoding="utf-8")); print(f"PASS: {validate(d)} KMnO4 validation groups")
 except (OSError,json.JSONDecodeError,AssertionError,KeyError,TypeError) as e:
  print(f"FAIL: {e}",file=sys.stderr); raise SystemExit(1)
