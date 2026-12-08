#!/usr/bin/env python3
"""N001 offline QC engine. No instrument control or biological certification."""
import argparse, json, math, sys
from datetime import datetime
from pathlib import Path

def finite(x):
    return isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x)

def issue(out,code,severity,message,evidence=None):
    out.append({"code":code,"severity":severity,"message":message,"evidence":evidence or {}})

def parse_time(s):
    try:
        d=datetime.fromisoformat(str(s).replace("Z","+00:00"))
        return d if d.tzinfo else None
    except Exception:
        return None

def check_series(rows,name,out,max_gap=None):
    if not isinstance(rows,list) or not rows:
        issue(out,"SERIES_EMPTY","CRITICAL",name+" stream is empty"); return
    seen=set(); previous=None
    for i,row in enumerate(rows):
        t=parse_time(row.get("timestamp"))
        if t is None:
            issue(out,"TIMESTAMP_INVALID","HIGH",name+" timestamp must be ISO-8601 with timezone",{"row":i}); continue
        if t in seen: issue(out,"TIMESTAMP_DUPLICATE","HIGH",name+" duplicate timestamp",{"row":i})
        seen.add(t)
        if previous is not None:
            dt=(t-previous).total_seconds()
            if dt<0: issue(out,"TIMESTAMP_NON_MONOTONIC","HIGH",name+" timestamps not increasing",{"row":i})
            if max_gap and dt>max_gap: issue(out,"TIMESERIES_GAP","MEDIUM",name+" gap exceeds configured limit",{"row":i,"gap_seconds":dt})
        previous=t
        for k,v in row.items():
            if k in ("timestamp","sample_id","qc_flag") or v is None or isinstance(v,(list,dict)):
                continue
            if not finite(v):
                issue(out,"NONFINITE_VALUE","HIGH",name+" field "+k+" is not finite numeric data",{"row":i})

def fit_linear(points):
    xs=[p["reference"] for p in points]; ys=[p["observed"] for p in points]
    if len(points)<2 or len(set(xs))<2: raise ValueError("need two distinct reference levels")
    xm=sum(xs)/len(xs); ym=sum(ys)/len(ys)
    den=sum((x-xm)**2 for x in xs)
    slope=sum((x-xm)*(y-ym) for x,y in zip(xs,ys))/den
    intercept=ym-slope*xm
    total=sum((y-ym)**2 for y in ys)
    residual=sum((y-(slope*x+intercept))**2 for x,y in zip(xs,ys))
    r2=1.0 if total==0 and residual==0 else (0.0 if total==0 else 1-residual/total)
    return slope,intercept,r2

def check_calibrations(cals,policy,out):
    for name,cal in (cals or {}).items():
        try: slope,intercept,r2=fit_linear(cal.get("points",[]))
        except Exception as e:
            issue(out,"CALIBRATION_INSUFFICIENT","CRITICAL",name+": "+str(e)); continue
        lim=(policy or {}).get(name,{})
        ev={"slope":slope,"intercept":intercept,"r_squared":r2}
        if r2<lim.get("min_r_squared",0.995): issue(out,"CALIBRATION_R2_LOW","HIGH",name+" calibration R² below policy",ev)
        if ("slope_min" in lim and slope<lim["slope_min"]) or ("slope_max" in lim and slope>lim["slope_max"]):
            issue(out,"CALIBRATION_SLOPE_RANGE","HIGH",name+" slope outside policy",ev)
        if "intercept_abs_max" in lim and abs(intercept)>lim["intercept_abs_max"]:
            issue(out,"CALIBRATION_INTERCEPT_RANGE","HIGH",name+" intercept outside policy",ev)
        if not all(cal.get(k) for k in ("instrument_id","standard_id","calibrated_at")):
            issue(out,"CALIBRATION_PROVENANCE_MISSING","HIGH",name+" calibration provenance incomplete",ev)
        cal["computed_fit"]={"slope":slope,"intercept":intercept,"r_squared":r2}

def solve3(matrix,vector):
    a=[list(map(float,matrix[i]))+[float(vector[i])] for i in range(3)]
    for col in range(3):
        pivot=max(range(col,3),key=lambda r:abs(a[r][col]))
        if abs(a[pivot][col])<1e-12: raise ValueError("singular response matrix")
        a[col],a[pivot]=a[pivot],a[col]
        q=a[col][col]; a[col]=[v/q for v in a[col]]
        for r in range(3):
            if r!=col:
                q=a[r][col]; a[r]=[a[r][c]-q*a[col][c] for c in range(4)]
    return [a[i][3] for i in range(3)]

def check_isotopes(rows,out):
    if not rows: issue(out,"ISOTOPE_DATA_MISSING","HIGH","No isotope records supplied"); return
    for i,r in enumerate(rows):
        keys=("observed_m32_m34_m36","background_m32_m34_m36","natural_abundance_m32_m34_m36")
        m=r.get("instrument_response_matrix")
        if not all(isinstance(r.get(k),list) and len(r[k])==3 for k in keys) or not isinstance(m,list) or len(m)!=3 or any(not isinstance(x,list) or len(x)!=3 for x in m):
            issue(out,"ISOTOPE_INPUT_MISSING","HIGH","Isotope correction needs three vectors and a 3x3 response matrix",{"row":i}); continue
        vals=[v for k in keys for v in r[k]]+[v for x in m for v in x]
        if not all(finite(v) for v in vals):
            issue(out,"ISOTOPE_INPUT_NONFINITE","HIGH","Isotope correction input is non-finite",{"row":i}); continue
        try: corrected=solve3(m,[r[keys[0]][j]-r[keys[1]][j] for j in range(3)])
        except Exception:
            issue(out,"ISOTOPE_MATRIX_INVALID","CRITICAL","Instrument response matrix is singular",{"row":i}); continue
        total=sum(corrected); nat=sum(r[keys[2]])
        if total<=0 or nat<=0 or min(corrected)<0:
            issue(out,"ISOTOPE_CORRECTION_INVALID","HIGH","Corrected isotope fractions invalid",{"row":i}); continue
        frac=[v/total for v in corrected]; natfrac=[v/nat for v in r[keys[2]]]
        r["engine_corrected_fractions_m32_m34_m36"]=frac
        r["engine_delta_vs_natural_abundance"]=[frac[j]-natfrac[j] for j in range(3)]
        if not finite(r.get("water_18o_enrichment_fraction")):
            issue(out,"WATER_ENRICHMENT_MISSING","HIGH","Measured water 18O enrichment required for source attribution",{"row":i})

def check_mass_balance(rows,out):
    required=("carbon_in_mol","carbon_out_mol","carbon_accumulation_mol","oxygen_in_mol","oxygen_out_mol","oxygen_accumulation_mol")
    for i,b in enumerate(rows or []):
        if not b.get("system_boundary_defined") or not b.get("all_fluxes_accounted"):
            issue(out,"MASS_BOUNDARY_UNDEFINED","HIGH","Cannot assess balance without defined boundary and accounted fluxes",{"row":i}); continue
        if not all(finite(b.get(k)) for k in required):
            issue(out,"MASS_TERMS_MISSING","HIGH","Missing/non-finite elemental balance term",{"row":i}); continue
        ct=b.get("carbon_tolerance_mol"); ot=b.get("oxygen_tolerance_mol")
        if not finite(ct) or not finite(ot) or ct<0 or ot<0:
            issue(out,"MASS_TOLERANCE_MISSING","HIGH","Uncertainty-derived C and O tolerances required",{"row":i}); continue
        cr=b["carbon_in_mol"]-b["carbon_out_mol"]-b["carbon_accumulation_mol"]
        ox=b["oxygen_in_mol"]-b["oxygen_out_mol"]-b["oxygen_accumulation_mol"]
        if abs(cr)>ct or abs(ox)>ot:
            issue(out,"MASS_RESIDUAL_HIGH","HIGH","Elemental residual exceeds declared uncertainty tolerance",{"row":i,"carbon_residual_mol":cr,"oxygen_residual_mol":ox,"carbon_tolerance_mol":ct,"oxygen_tolerance_mol":ot})

def validate(data):
    out=[]; gap=data.get("policy",{}).get("max_gap_seconds")
    for n in ("o2_flux","co2_flux","oxygen_isotopes"): check_series(data.get(n,[]),n,out,gap)
    check_calibrations(data.get("calibrations",{}),data.get("policy",{}).get("calibration",{}),out)
    check_isotopes(data.get("oxygen_isotopes",[]),out)
    check_mass_balance(data.get("mass_balance",[]),out)
    critical=any(x["severity"]=="CRITICAL" for x in out); high=any(x["severity"]=="HIGH" for x in out)
    status="HOLD" if critical or high else ("PASS_WITH_WARNINGS" if out else "PASS")
    return {"engine":"N001_DATA_VALIDATION_ENGINE","status":status,"issues":out,
      "summary":{"issue_count":len(out),"critical":sum(x["severity"]=="CRITICAL" for x in out),"high":sum(x["severity"]=="HIGH" for x in out),"medium":sum(x["severity"]=="MEDIUM" for x in out)},
      "limitations":["No universal O2:CO2 ratio is assumed.","Isotope correction requires instrument-specific response matrix, background and measured water enrichment.","Mass balance is only evaluated for declared boundaries with uncertainty-based tolerances.","PASS means configured QC checks passed, not that a biological mechanism is proven."]}

def main():
    p=argparse.ArgumentParser(); p.add_argument("input",type=Path); p.add_argument("--output",type=Path); a=p.parse_args()
    result=validate(json.loads(a.input.read_text(encoding="utf-8"))); rendered=json.dumps(result,indent=2,ensure_ascii=False)
    if a.output: a.output.write_text(rendered+"\\n",encoding="utf-8")
    else: print(rendered)
    sys.exit(0 if result["status"] in ("PASS","PASS_WITH_WARNINGS") else 2)
if __name__=="__main__": main()
