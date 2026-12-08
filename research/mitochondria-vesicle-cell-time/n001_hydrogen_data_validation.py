#!/usr/bin/env python3
"""N001 Hydrogen extension for the existing O2/CO2 QC engine.
Offline validation only; no instrument control or production instructions.
"""
import argparse, importlib.util, json, math, sys
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent / "n001_data_validation_engine.py"
_spec = importlib.util.spec_from_file_location("n001_base_engine", BASE)
_base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_base)

def _finite(x):
    return isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x)

def _issue(out, code, severity, message, evidence=None):
    out.append({"code":code,"severity":severity,"message":message,"evidence":evidence or {}})

def _time(s):
    try:
        d=datetime.fromisoformat(str(s).replace("Z","+00:00"))
        return d if d.tzinfo else None
    except Exception:
        return None

def _series(rows,name,out,max_gap=None):
    if not isinstance(rows,list) or not rows:
        _issue(out,"H2_SERIES_EMPTY","HIGH",name+" stream is empty")
        return
    seen=set(); prev=None
    for i,row in enumerate(rows):
        if not isinstance(row,dict):
            _issue(out,"H2_ROW_INVALID","HIGH",name+" row must be an object",{"row":i}); continue
        t=_time(row.get("timestamp"))
        if t is None:
            _issue(out,"H2_TIMESTAMP_INVALID","HIGH",name+" timestamp must be timezone-aware ISO-8601",{"row":i}); continue
        if t in seen: _issue(out,"H2_TIMESTAMP_DUPLICATE","HIGH",name+" duplicate timestamp",{"row":i})
        seen.add(t)
        if prev is not None:
            dt=(t-prev).total_seconds()
            if dt<=0: _issue(out,"H2_TIMESTAMP_ORDER","HIGH",name+" timestamps must strictly increase",{"row":i,"delta_seconds":dt})
            if max_gap and dt>max_gap: _issue(out,"H2_TIMESERIES_GAP","MEDIUM",name+" gap exceeds policy",{"row":i,"gap_seconds":dt})
        prev=t
        for k,v in row.items():
            if k in ("timestamp","sample_id","system_id","basis","components","qc_flag","pressure_basis","method","instrument_id","standard_id","organism_or_strain","evidence_level","reference_composition","calibration_id","calibration_status","gross_or_net","flux_type","unit") or v is None: continue
            if isinstance(v,(int,float)) and not _finite(v):
                _issue(out,"H2_NONFINITE","HIGH",name+" contains non-finite value",{"row":i,"field":k})

def _gas_composition(rows,policy,out):
    if not rows:
        _issue(out,"GAS_COMPOSITION_MISSING","HIGH","No gas-composition records supplied"); return
    tol=(policy or {}).get("gas_fraction_sum_tolerance",0.02)
    for i,r in enumerate(rows):
        comps=r.get("components")
        if not isinstance(comps,dict) or not comps:
            _issue(out,"GAS_COMPONENTS_MISSING","HIGH","Gas composition requires named component mole fractions",{"row":i}); continue
        vals=list(comps.values())
        if not all(_finite(v) and 0<=v<=1 for v in vals):
            _issue(out,"GAS_FRACTION_INVALID","HIGH","Gas component fractions must be finite and within [0,1]",{"row":i}); continue
        total=sum(vals)
        if abs(total-1)>tol:
            _issue(out,"GAS_FRACTION_SUM","HIGH","Gas composition fractions do not sum to unity within policy",{"row":i,"sum":total,"tolerance":tol})
        if "H2" not in comps:
            _issue(out,"GAS_H2_COMPONENT_MISSING","HIGH","Gas composition must explicitly report H2",{"row":i})
        if r.get("basis") not in ("wet","dry"):
            _issue(out,"GAS_BASIS_MISSING","HIGH","Gas composition basis must be explicitly wet or dry",{"row":i})

def _h2_inventory_flux(rows,policy,out):
    """Calculate net apparent inventory change only; never infer gross production/uptake."""
    if not rows:
        _issue(out,"H2_FLUX_MISSING","HIGH","No H2 inventory time series supplied"); return []
    R=8.31446261815324
    groups={}
    for i,r in enumerate(rows):
        sid=r.get("system_id") or r.get("sample_id")
        if not sid:
            _issue(out,"H2_SYSTEM_ID_MISSING","HIGH","H2 inventory row requires system_id or sample_id",{"row":i}); continue
        required=("h2_mole_fraction","total_pressure_pa","headspace_volume_m3","temperature_k")
        if not all(_finite(r.get(k)) for k in required):
            _issue(out,"H2_INVENTORY_TERMS_MISSING","HIGH","H2 inventory needs mole fraction, absolute pressure, headspace volume and absolute temperature",{"row":i}); continue
        y,p,v,t=(r[k] for k in required)
        if not (0<=y<=1 and p>0 and v>0 and t>0):
            _issue(out,"H2_INVENTORY_TERMS_INVALID","HIGH","H2 inventory physical inputs outside valid domain",{"row":i}); continue
        if r.get("pressure_basis")!="absolute":
            _issue(out,"H2_PRESSURE_BASIS_MISSING","HIGH","Pressure must be explicitly absolute",{"row":i}); continue
        # n(H2) = y_H2 * P_abs * V_headspace / (R*T)
        n_gas=y*p*v/(R*t)
        n_liquid=r.get("dissolved_h2_mol",0.0)
        if not _finite(n_liquid) or n_liquid<0:
            _issue(out,"H2_DISSOLVED_INVENTORY_INVALID","HIGH","Dissolved H2 inventory must be nonnegative measured mol",{"row":i}); continue
        groups.setdefault(sid,[]).append((i,_time(r.get("timestamp")),n_gas+n_liquid,n_gas,n_liquid))
    derived=[]
    for sid,items in groups.items():
        items=[x for x in items if x[1] is not None]
        items.sort(key=lambda x:x[1])
        for a,b in zip(items,items[1:]):
            ia,ta,na,_,_=a; ib,tb,nb,_,_=b
            if ta is None or tb is None: continue
            dt=(tb-ta).total_seconds()
            if dt<=0: continue
            derived.append({"system_id":sid,"from_row":ia,"to_row":ib,"delta_h2_inventory_mol":nb-na,
                            "net_apparent_inventory_flux_mol_s":(nb-na)/dt,"interval_seconds":dt,
                            "interpretation":"NET_INVENTORY_CHANGE_ONLY_NOT_GROSS_PRODUCTION_OR_UPTAKE"})
    return derived

def _direct_flux(rows,name,out):
    if not rows:
        _issue(out,name+"_MISSING","HIGH",name+" stream missing; gross production and uptake cannot be inferred from net inventory change"); return
    for i,r in enumerate(rows):
        v=r.get("flux_mol_s")
        if not _finite(v) or v<0:
            _issue(out,name+"_INVALID","HIGH",name+" requires nonnegative measured/estimated flux_mol_s with method metadata",{"row":i})
        if not r.get("method") or not r.get("sample_id"):
            _issue(out,name+"_PROVENANCE_MISSING","HIGH",name+" requires method and sample_id",{"row":i})

def _hydrogenase(rows,out):
    if not rows:
        _issue(out,"HYDROGENASE_EVIDENCE_MISSING","HIGH","No hydrogenase evidence records supplied"); return
    allowed={"gene","transcript","protein","activity"}
    for i,r in enumerate(rows):
        level=r.get("evidence_level")
        if level not in allowed:
            _issue(out,"HYDROGENASE_LEVEL_INVALID","HIGH","Evidence level must be gene, transcript, protein or activity",{"row":i}); continue
        for k in ("sample_id","organism_or_strain","method","timestamp"):
            if not r.get(k): _issue(out,"HYDROGENASE_PROVENANCE_MISSING","HIGH","Hydrogenase evidence missing "+k,{"row":i})
        if level=="activity" and r.get("direct_h2_measurement") is not True:
            _issue(out,"HYDROGENASE_ACTIVITY_NOT_DIRECT","HIGH","Activity claim requires direct H2 measurement or must remain indirect assay evidence",{"row":i})
        if level in ("gene","transcript","protein"):
            _issue(out,"HYDROGENASE_MOLECULAR_NOT_FLUX","MEDIUM","Molecular evidence is not a measurement of H2 production or uptake flux",{"row":i,"evidence_level":level})

def _h_balance(rows,out):
    if not rows:
        _issue(out,"H_ATOM_BALANCE_MISSING","HIGH","No hydrogen-atom balance records supplied"); return
    req=("hydrogen_in_mol_atoms","hydrogen_out_mol_atoms","hydrogen_accumulation_mol_atoms","hydrogen_tolerance_mol_atoms")
    for i,b in enumerate(rows):
        if not b.get("system_boundary_defined") or not b.get("all_hydrogen_fluxes_accounted"):
            _issue(out,"H_ATOM_BOUNDARY_UNDEFINED","HIGH","Hydrogen atom balance requires a defined boundary and all relevant H-bearing inputs/outputs",{"row":i}); continue
        if not all(_finite(b.get(k)) for k in req) or b["hydrogen_tolerance_mol_atoms"]<0:
            _issue(out,"H_ATOM_TERMS_MISSING","HIGH","Hydrogen atom balance terms and nonnegative uncertainty tolerance are required",{"row":i}); continue
        residual=b["hydrogen_in_mol_atoms"]-b["hydrogen_out_mol_atoms"]-b["hydrogen_accumulation_mol_atoms"]
        if abs(residual)>b["hydrogen_tolerance_mol_atoms"]:
            _issue(out,"H_ATOM_RESIDUAL_HIGH","HIGH","Hydrogen atom residual exceeds declared uncertainty tolerance",{"row":i,"residual_mol_atoms":residual,"tolerance_mol_atoms":b["hydrogen_tolerance_mol_atoms"]})

def validate(data):
    base=_base.validate(data)
    out=list(base.get("issues",[]))
    h=data.get("hydrogen",{})
    policy=data.get("policy",{})
    cals=data.get("calibrations",{}) or {}
    h2cal=next((v for k,v in cals.items() if str(k).lower() in ("h2","hydrogen","h2_detector","hydrogen_detector")),None)
    if not isinstance(h2cal,dict):
        _issue(out,"H2_CALIBRATION_MISSING","HIGH","An explicit H2 detector calibration with standard provenance is required")
    elif not all(h2cal.get(k) for k in ("instrument_id","standard_id","calibrated_at","points")):
        _issue(out,"H2_CALIBRATION_PROVENANCE_MISSING","HIGH","H2 calibration requires instrument_id, standard_id, calibrated_at and calibration points")
    max_gap=policy.get("max_gap_seconds")
    _series(h.get("inventory_timeseries",[]),"h2_inventory_timeseries",out,max_gap)
    _series(h.get("production_flux",[]),"h2_production_flux",out,max_gap)
    _series(h.get("uptake_flux",[]),"h2_uptake_flux",out,max_gap)
    _gas_composition(h.get("gas_composition",[]),h.get("policy",{}),out)
    _direct_flux(h.get("production_flux",[]),"H2_PRODUCTION_FLUX",out)
    _direct_flux(h.get("uptake_flux",[]),"H2_UPTAKE_FLUX",out)
    derived=_h2_inventory_flux(h.get("inventory_timeseries",[]),policy,out)
    _hydrogenase(h.get("hydrogenase_evidence",[]),out)
    _h_balance(h.get("hydrogen_atom_balance",[]),out)
    critical=any(x["severity"]=="CRITICAL" for x in out)
    high=any(x["severity"]=="HIGH" for x in out)
    medium=any(x["severity"]=="MEDIUM" for x in out)
    status="HOLD" if critical or high else ("PASS_WITH_WARNINGS" if medium else "PASS")
    return {"engine":"N001_O2_CO2_H2_INTEGRATED_VALIDATION_ENGINE","status":status,"issues":out,
            "derived_h2_net_inventory_flux":derived,
            "summary":{"issue_count":len(out),"critical":sum(x["severity"]=="CRITICAL" for x in out),
                       "high":sum(x["severity"]=="HIGH" for x in out),"medium":sum(x["severity"]=="MEDIUM" for x in out)},
            "base_o2_co2_engine":base.get("engine"),
            "limitations":base.get("limitations",[])+[
              "Net H2 inventory change is not gross H2 production or gross uptake; gross streams require independent method-backed inputs.",
              "Hydrogenase gene/transcript/protein evidence is not H2 flux. Activity evidence requires direct H2 measurement to support a direct activity claim.",
              "Hydrogen atom balance counts moles of H atoms, not moles of H2 molecules; every H-bearing stream inside the declared boundary must be accounted for.",
              "Headspace inventory uses ideal-gas conversion from measured absolute pressure, temperature, volume and H2 mole fraction; dissolved H2 is included only when supplied as measured mol.",
              "A PASS is configured data QC only, not proof of mechanism, organism identity, clinical benefit or process safety.",
              "This module is offline research QC and does not control instruments or provide operating instructions."
            ]}

def main():
    p=argparse.ArgumentParser(); p.add_argument("input",type=Path); p.add_argument("--output",type=Path); a=p.parse_args()
    result=validate(json.loads(a.input.read_text(encoding="utf-8")))
    rendered=json.dumps(result,indent=2,ensure_ascii=False)
    if a.output: a.output.write_text(rendered+"\n",encoding="utf-8")
    else: print(rendered)
    sys.exit(0 if result["status"] in ("PASS","PASS_WITH_WARNINGS") else 2)
if __name__=="__main__": main()
