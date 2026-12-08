"""N001 synthetic anomaly guard for noble-gas QC. SIMULATION_ONLY; no instrument control."""
from __future__ import annotations
from math import isfinite, isclose

def _num(x):
    return isinstance(x,(int,float)) and not isinstance(x,bool) and isfinite(x)

def _issue(code, severity, evidence):
    return {"code":code,"severity":severity,"evidence":evidence}

def _exceeds(value, limit):
    """Treat floating-point representations of the exact boundary as equal."""
    return value > limit and not isclose(value, limit, rel_tol=1e-12, abs_tol=0.0)

def check_isotope_interference(record):
    """Require explicit interference assessment and a documented correction or HOLD."""
    out=[]
    if record.get("interference_detected") is True:
        if not record.get("interfering_species") or not record.get("affected_mz"):
            out.append(_issue("NG_ISOTOPE_INTERFERENCE_METADATA_MISSING","HIGH",{}))
        if not record.get("correction_method") or record.get("correction_validated") is not True:
            out.append(_issue("NG_ISOTOPE_INTERFERENCE_UNRESOLVED","HIGH",{
                "gas":record.get("gas"),"interfering_species":record.get("interfering_species"),
                "affected_mz":record.get("affected_mz")}))
    elif record.get("interference_assessment_complete") is not True:
        out.append(_issue("NG_ISOTOPE_INTERFERENCE_NOT_ASSESSED","MEDIUM",{"gas":record.get("gas")}))
    return out

def check_calibration_drift(record):
    """Detect monotonic QC-reference residual drift across sequence positions."""
    out=[]
    pts=record.get("qc_sequence",[])
    limit=record.get("max_abs_drift_per_position")
    if not isinstance(pts,list) or len(pts)<3 or not _num(limit) or limit<0:
        return [_issue("NG_CALIBRATION_DRIFT_ASSESSMENT_INCOMPLETE","HIGH",{})]
    if any(not isinstance(p,dict) or not _num(p.get("position")) or
           not _num(p.get("reference")) or not _num(p.get("observed")) for p in pts):
        return [_issue("NG_CALIBRATION_DRIFT_POINTS_INVALID","HIGH",{})]
    pts=sorted(pts,key=lambda p:p["position"])
    xs=[p["position"] for p in pts]
    rs=[p["observed"]-p["reference"] for p in pts]
    xm=sum(xs)/len(xs); rm=sum(rs)/len(rs)
    den=sum((x-xm)**2 for x in xs)
    if den<=0:
        return [_issue("NG_CALIBRATION_DRIFT_POSITIONS_INVALID","HIGH",{})]
    slope=sum((x-xm)*(r-rm) for x,r in zip(xs,rs))/den
    if _exceeds(abs(slope),limit):
        out.append(_issue("NG_CALIBRATION_DRIFT_DETECTED","HIGH",{
            "residual_slope_per_position":slope,"limit":limit,
            "first_residual":rs[0],"last_residual":rs[-1]}))
    return out

def check_inventory_balance(record):
    """Flag unexplained species inventory deficit; do not infer a physical leak source."""
    keys=("measured_inflow_mol","measured_outflow_mol","measured_accumulation_mol","tolerance_mol")
    if record.get("boundary_defined") is not True or record.get("all_streams_accounted") is not True:
        return [_issue("NG_INVENTORY_BOUNDARY_INCOMPLETE","HIGH",{})]
    if any(not _num(record.get(k)) or record[k]<0 for k in keys):
        return [_issue("NG_INVENTORY_BALANCE_INPUT_INVALID","HIGH",{})]
    residual=record["measured_inflow_mol"]-record["measured_outflow_mol"]-record["measured_accumulation_mol"]
    if _exceeds(abs(residual),record["tolerance_mol"]):
        return [_issue("NG_INVENTORY_BALANCE_RESIDUAL","HIGH",{
            "unexplained_residual_mol":residual,"tolerance_mol":record["tolerance_mol"],
            "interpretation":"UNEXPLAINED_BALANCE_DEFICIT_OR_SURPLUS; NOT_PROOF_OF_PHYSICAL_LEAK"})]
    return []

def check_recovery_balance(record):
    """Independent recovery closure guard; recovery ratio is not purity or energy efficiency."""
    keys=("feed_species_mol","product_species_mol","tail_species_mol","measured_loss_species_mol","accumulation_mol","tolerance_mol")
    if record.get("boundary_defined") is not True or record.get("all_streams_accounted") is not True:
        return [_issue("NG_RECOVERY_BOUNDARY_INCOMPLETE","HIGH",{})]
    if any(not _num(record.get(k)) or record[k]<0 for k in keys):
        return [_issue("NG_RECOVERY_BALANCE_INPUT_INVALID","HIGH",{})]
    if record["feed_species_mol"]<=0:
        return [_issue("NG_RECOVERY_FEED_INVALID","HIGH",{})]
    residual=record["feed_species_mol"]-record["product_species_mol"]-record["tail_species_mol"]-record["measured_loss_species_mol"]-record["accumulation_mol"]
    out=[]
    if _exceeds(abs(residual),record["tolerance_mol"]):
        out.append(_issue("NG_RECOVERY_BALANCE_FAILURE","HIGH",{
            "residual_mol":residual,"tolerance_mol":record["tolerance_mol"]}))
    recovery=record["product_species_mol"]/record["feed_species_mol"]
    if recovery>1+1e-12:
        out.append(_issue("NG_RECOVERY_RATIO_ABOVE_ONE","HIGH",{"recovery_fraction":recovery}))
    return out

def validate_anomaly_suite(suite):
    cases=suite.get("cases",[])
    results=[]
    for case in cases:
        kind=case.get("anomaly_type")
        record=case.get("record",{})
        fn={"isotope_interference":check_isotope_interference,
            "calibration_drift":check_calibration_drift,
            "inventory_leakage":check_inventory_balance,
            "recovery_balance_failure":check_recovery_balance}.get(kind)
        issues=fn(record) if fn else [_issue("NG_ANOMALY_TYPE_UNKNOWN","HIGH",{"type":kind})]
        results.append({"case_id":case.get("case_id"),"anomaly_type":kind,
                        "expected_issue":case.get("expected_issue"),
                        "detected":any(x["code"]==case.get("expected_issue") for x in issues),
                        "issues":issues})
    return {"suite_id":suite.get("suite_id"),"dataset_class":"SYNTHETIC_TEST_DATA",
            "mode":"SIMULATION_ONLY","results":results,
            "status":"PASS" if results and all(x["detected"] for x in results) else "HOLD"}
