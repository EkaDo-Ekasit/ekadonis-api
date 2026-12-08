import importlib.util, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from n001_noble_gas_anomaly_guard import (
 check_isotope_interference, check_calibration_drift,
 check_inventory_balance, check_recovery_balance)
from n001_noble_gas_hold_router import propagate_hold, release_to_review, ROOMS
from n001_noble_gas_test_metrics import confusion_counts

class NobleGasFalsePositiveNegativeTests(unittest.TestCase):
 def test_clean_controls_zero_false_positives(self):
  cases=[
   check_isotope_interference({"interference_assessment_complete":True}),
   check_calibration_drift({"qc_sequence":[
    {"position":1,"reference":1,"observed":1.001},
    {"position":2,"reference":2,"observed":2.001},
    {"position":3,"reference":3,"observed":3.001}],
    "max_abs_drift_per_position":0.001}),
   check_inventory_balance({"boundary_defined":True,"all_streams_accounted":True,
    "measured_inflow_mol":10,"measured_outflow_mol":7,
    "measured_accumulation_mol":3,"tolerance_mol":0.01}),
   check_recovery_balance({"boundary_defined":True,"all_streams_accounted":True,
    "feed_species_mol":100,"product_species_mol":80,"tail_species_mol":15,
    "measured_loss_species_mol":3,"accumulation_mol":2,"tolerance_mol":0.01})]
  rows=[{"expected_anomaly":False,"detected_anomaly":bool(x)} for x in cases]
  m=confusion_counts(rows)
  self.assertEqual(m["FP"],0); self.assertEqual(m["TN"],4)
  self.assertEqual(m["false_positive_rate"],0.0)

 def test_injected_faults_zero_false_negatives(self):
  cases=[
   check_isotope_interference({"interference_detected":True,"interfering_species":"SYNTH-X",
    "affected_mz":22,"correction_method":None,"correction_validated":False}),
   check_calibration_drift({"qc_sequence":[
    {"position":1,"reference":1,"observed":1.0},
    {"position":2,"reference":1,"observed":1.02},
    {"position":3,"reference":1,"observed":1.04}],
    "max_abs_drift_per_position":0.001}),
   check_inventory_balance({"boundary_defined":True,"all_streams_accounted":True,
    "measured_inflow_mol":10,"measured_outflow_mol":6,"measured_accumulation_mol":3,
    "tolerance_mol":0.01}),
   check_recovery_balance({"boundary_defined":True,"all_streams_accounted":True,
    "feed_species_mol":100,"product_species_mol":90,"tail_species_mol":5,
    "measured_loss_species_mol":0,"accumulation_mol":0,"tolerance_mol":0.1})]
  rows=[{"expected_anomaly":True,"detected_anomaly":bool(x)} for x in cases]
  m=confusion_counts(rows)
  self.assertEqual(m["FN"],0); self.assertEqual(m["TP"],4)
  self.assertEqual(m["false_negative_rate"],0.0)

class NobleGasBoundaryTests(unittest.TestCase):
 def test_inventory_exact_tolerance_is_not_flagged(self):
  out=check_inventory_balance({"boundary_defined":True,"all_streams_accounted":True,
   "measured_inflow_mol":10,"measured_outflow_mol":9,"measured_accumulation_mol":0.9,
   "tolerance_mol":0.1})
  self.assertEqual(out,[])
 def test_inventory_just_outside_tolerance_is_flagged(self):
  out=check_inventory_balance({"boundary_defined":True,"all_streams_accounted":True,
   "measured_inflow_mol":10,"measured_outflow_mol":9,"measured_accumulation_mol":0.899999,
   "tolerance_mol":0.1})
  self.assertIn("NG_INVENTORY_BALANCE_RESIDUAL",[x["code"] for x in out])
 def test_recovery_exact_tolerance_is_not_flagged(self):
  out=check_recovery_balance({"boundary_defined":True,"all_streams_accounted":True,
   "feed_species_mol":100,"product_species_mol":80,"tail_species_mol":19.9,
   "measured_loss_species_mol":0,"accumulation_mol":0,"tolerance_mol":0.1})
  self.assertEqual(out,[])
 def test_recovery_just_outside_tolerance_is_flagged(self):
  out=check_recovery_balance({"boundary_defined":True,"all_streams_accounted":True,
   "feed_species_mol":100,"product_species_mol":80,"tail_species_mol":19.899999,
   "measured_loss_species_mol":0,"accumulation_mol":0,"tolerance_mol":0.1})
  self.assertIn("NG_RECOVERY_BALANCE_FAILURE",[x["code"] for x in out])
 def test_negative_and_nan_inputs_are_rejected(self):
  import math
  base={"boundary_defined":True,"all_streams_accounted":True,"measured_inflow_mol":1,
   "measured_outflow_mol":0.5,"measured_accumulation_mol":0.5,"tolerance_mol":0.01}
  for value in (-1,float("nan"),float("inf")):
   row=dict(base); row["measured_inflow_mol"]=value
   self.assertIn("NG_INVENTORY_BALANCE_INPUT_INVALID",
    [x["code"] for x in check_inventory_balance(row)])

class UnifiedEngineHoldIntegrationTests(unittest.TestCase):
 def test_high_severity_engine_result_propagates_hold_to_six_rooms(self):
  import importlib.util
  p=ROOT/"n001_noble_gas_unified_engine.py"
  spec=importlib.util.spec_from_file_location("n001_engine_hold_test",p)
  engine=importlib.util.module_from_spec(spec); spec.loader.exec_module(engine)
  result=engine.validate({"run_upstream_validation":False,"calibrations":{},
   "noble_gases":{"bulk_composition":[],"isotope_signature":[],
   "inventory_timeseries":[],"recovery_performance":[]}})
  self.assertEqual(result["status"],"HOLD")
  receipt=result["hold_propagation"]
  self.assertEqual(receipt["status"],"HOLD")
  self.assertEqual(receipt["room_count"],6)
  self.assertTrue(all(x["state"]=="HOLD" and x["quarantined"] and
   not x["promotion_allowed"] for x in receipt["hold_receipts"]))

class NobleGasHoldPropagationTests(unittest.TestCase):
 def test_hold_propagates_to_all_six_rooms_without_promotion(self):
  event={"event_id":"SYNTH-HOLD-001","origin_room":"03","reason_code":"SOURCE_UNVERIFIED",
   "source_id":"SYNTH-SOURCE-UNKNOWN","status":"HOLD","promotion_allowed":False,
   "lineage":["SYNTH-ROOT"]}
  result=propagate_hold(event)
  self.assertEqual(result["status"],"HOLD")
  self.assertEqual([x["room_code"] for x in result["hold_receipts"]],list(ROOMS))
  self.assertTrue(all(x["state"]=="HOLD" and x["quarantined"] and
   not x["promotion_allowed"] for x in result["hold_receipts"]))
  self.assertTrue(result["source_event_preserved"])
 def test_missing_source_metadata_remains_hold(self):
  event={"event_id":"SYNTH-HOLD-002","origin_room":"03","reason_code":"UNKNOWN",
   "status":"HOLD","promotion_allowed":False}
  result=propagate_hold(event)
  self.assertEqual(result["status"],"HOLD")
  self.assertTrue(all(x["reason_code"]=="HOLD_INCOMPLETE_PROVENANCE"
   for x in result["hold_receipts"]))
 def test_release_requires_all_gates_and_never_auto_accepts(self):
  event={"event_id":"SYNTH-HOLD-003"}
  partial=release_to_review(event,{"source_verified":True,"reviewer_id":"SYNTH-REVIEWER"})
  self.assertEqual(partial["status"],"HOLD")
  self.assertFalse(partial["released"])
  approvals={"source_verified":True,"permission_granted":True,"evidence_reviewed":True,
   "integrity_passed":True,"reviewer_id":"SYNTH-REVIEWER"}
  released=release_to_review(event,approvals)
  self.assertEqual(released["status"],"REVIEW_READY")
  self.assertFalse(released["promotion_allowed"])
  self.assertEqual(released["next_gate"],"INDEPENDENT_REVIEW_REQUIRED")

if __name__=="__main__": unittest.main()
