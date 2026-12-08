#!/usr/bin/env python3
"""N001 Argon extension composed with O2/CO2/H2 QC. Offline only."""
import argparse, importlib.util, json, math, sys
from datetime import datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("n001_h2",ROOT/"n001_hydrogen_data_validation.py")
h2=importlib.util.module_from_spec(sp); sp.loader.exec_module(h2)
def finite(x): return isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x)
def issue(o,c,s,m,e=None): o.append({"code":c,"severity":s,"message":m,"evidence":e or {}})
def dt(s):
 try:
  x=datetime.fromisoformat(str(s).replace("Z","+00:00")); return x if x.tzinfo else None
 except Exception: return None
def check_series(rows,out,max_gap=None):
 if not isinstance(rows,list) or not rows: issue(out,"AR_SERIES_MISSING","HIGH","Argon inventory time series missing"); return
 prev={}; seen=set()
 for i,r in enumerate(rows):
  t=dt(r.get("timestamp")) if isinstance(r,dict) else None; sid=(r.get("system_id") or r.get("sample_id")) if isinstance(r,dict) else None
  if t is None: issue(out,"AR_TIMESTAMP_INVALID","HIGH","Timezone-aware ISO-8601 timestamp required",{"row":i}); continue
  if not sid: issue(out,"AR_SYSTEM_ID_MISSING","HIGH","system_id or sample_id required",{"row":i}); continue
  if (sid,t) in seen: issue(out,"AR_TIMESTAMP_DUPLICATE","HIGH","Duplicate timestamp",{"row":i})
  seen.add((sid,t))
  if sid in prev:
   gap=(t-prev[sid]).total_seconds()
   if gap<=0: issue(out,"AR_TIMESTAMP_ORDER","HIGH","Timestamps must increase per system",{"row":i})
   if max_gap and gap>max_gap: issue(out,"AR_TIME_GAP","MEDIUM","Time gap exceeds policy",{"row":i,"gap_seconds":gap})
  prev[sid]=t
def check_composition(rows,policy,out):
 if not rows: issue(out,"AR_GAS_COMPOSITION_MISSING","HIGH","Gas composition missing"); return
 tol=(policy or {}).get("gas_fraction_sum_tolerance",0.02)
 for i,r in enumerate(rows):
  c=r.get("components")
  if r.get("basis") not in ("wet","dry"): issue(out,"AR_GAS_BASIS_MISSING","HIGH","Declare wet or dry basis",{"row":i})
  if not isinstance(c,dict) or not c: issue(out,"AR_COMPONENTS_MISSING","HIGH","Named component fractions required",{"row":i}); continue
  if "Ar" not in c: issue(out,"AR_COMPONENT_MISSING","HIGH","Ar component must be explicit",{"row":i})
  if not all(finite(v) and 0<=v<=1 for v in c.values()): issue(out,"AR_FRACTION_INVALID","HIGH","Fractions must be finite in [0,1]",{"row":i}); continue
  if abs(sum(c.values())-1)>tol: issue(out,"AR_FRACTION_SUM","HIGH","Gas fractions do not close",{"row":i,"sum":sum(c.values()),"tolerance":tol})
def check_calibration(cals,out,policy):
 c=(cals or {}).get("Ar") or (cals or {}).get("argon")
 if not isinstance(c,dict): issue(out,"AR_CALIBRATION_MISSING","HIGH","Explicit Ar calibration required"); return
 for k in ("instrument_id","standard_id","calibrated_at","points"):
  if not c.get(k): issue(out,"AR_CALIBRATION_PROVENANCE_MISSING","HIGH","Calibration missing "+k)
 pts=c.get("points",[])
 if not isinstance(pts,list) or len(pts)<2 or not all(isinstance(p,dict) and finite(p.get("reference")) and finite(p.get("observed")) for p in pts):
  issue(out,"AR_CALIBRATION_POINTS_INVALID","HIGH","At least two valid calibration points required"); return
 xs=[p["reference"] for p in pts]; ys=[p["observed"] for p in pts]; xm=sum(xs)/len(xs); ym=sum(ys)/len(ys); den=sum((x-xm)**2 for x in xs)
 if den<=0: issue(out,"AR_CALIBRATION_LEVELS_NOT_DISTINCT","HIGH","Reference levels must be distinct"); return
 slope=sum((x-xm)*(y-ym) for x,y in zip(xs,ys))/den; intercept=ym-slope*xm
 ss=sum((y-ym)**2 for y in ys); rr=sum((y-(slope*x+intercept))**2 for x,y in zip(xs,ys)); r2=1 if ss==0 and rr==0 else (0 if ss==0 else 1-rr/ss)
 c["computed_fit"]={"slope":slope,"intercept":intercept,"r_squared":r2}
 if r2<(policy or {}).get("min_calibration_r_squared",0.995): issue(out,"AR_CALIBRATION_R2_LOW","HIGH","Calibration fit below policy",c["computed_fit"])
def derive_inventory(rows,out):
 R=8.31446261815324; groups={}
 for i,r in enumerate(rows or []):
  try:
   y,p,v,t=(r[k] for k in ("ar_mole_fraction","total_pressure_pa","headspace_volume_m3","temperature_k"))
   if r.get("pressure_basis")!="absolute" or not all(finite(x) for x in (y,p,v,t)) or not 0<=y<=1 or min(p,v,t)<=0: raise ValueError("invalid absolute pressure, Ar fraction, volume or temperature")
   n=y*p*v/(R*t)
   if "dissolved_ar_mol" in r:
    d=r["dissolved_ar_mol"]
    if not finite(d) or d<0: raise ValueError("dissolved_ar_mol must be measured nonnegative moles")
    n+=d
   sid=r.get("system_id") or r.get("sample_id"); stamp=dt(r.get("timestamp"))
   if not sid or stamp is None: raise ValueError("valid system ID and timestamp required")
   groups.setdefault(sid,[]).append((stamp,n))
  except Exception as e: issue(out,"AR_INVENTORY_ROW_INVALID","HIGH",str(e),{"row":i})
 res=[]
 for sid,items in groups.items():
  items.sort(key=lambda x:x[0])
  for (a,na),(b,nb) in zip(items,items[1:]):
   sec=(b-a).total_seconds()
   if sec>0: res.append({"system_id":sid,"start":a.isoformat(),"end":b.isoformat(),"net_inventory_change_mol":nb-na,"net_inventory_rate_mol_s":(nb-na)/sec,"interpretation":"NET_INVENTORY_CHANGE_ONLY_NOT_GROSS_SOURCE_OR_SINK"})
 return res
def check_isotopes(rows,out):
 if not rows: issue(out,"AR_ISOTOPE_DATA_MISSING","MEDIUM","No isotope ratios supplied; bulk Ar checks remain separate"); return
 for i,r in enumerate(rows):
  for k in ("sample_id","method","instrument_id","timestamp","standard_id"):
   if not r.get(k): issue(out,"AR_ISOTOPE_PROVENANCE_MISSING","HIGH","Isotope record missing "+k,{"row":i})
  ratios=r.get("ratios",{})
  if not isinstance(ratios,dict) or not ratios: issue(out,"AR_ISOTOPE_RATIOS_MISSING","HIGH","Explicit isotope ratios required",{"row":i}); continue
  for k,v in ratios.items():
   if not finite(v) or v<=0: issue(out,"AR_ISOTOPE_RATIO_INVALID","HIGH","Ratios must be positive finite",{"row":i,"ratio":k})
  if r.get("mass_bias_correction_applied") is not True: issue(out,"AR_MASS_BIAS_CORRECTION_UNCONFIRMED","MEDIUM","Document mass-bias correction",{"row":i})
  if r.get("blank_correction_applied") is not True: issue(out,"AR_BLANK_CORRECTION_UNCONFIRMED","MEDIUM","Document blank correction",{"row":i})
def check_balance(rows,out):
 if not rows: issue(out,"AR_BALANCE_MISSING","HIGH","Argon mass balance missing"); return
 for i,b in enumerate(rows):
  keys=("argon_in_mol","argon_out_mol","argon_accumulation_mol","tolerance_mol")
  if b.get("system_boundary_defined") is not True or b.get("all_argon_streams_accounted") is not True: issue(out,"AR_BALANCE_BOUNDARY_UNDEFINED","HIGH","Complete boundary and all Ar streams required",{"row":i}); continue
  if not all(finite(b.get(k)) for k in keys) or b["tolerance_mol"]<0: issue(out,"AR_BALANCE_TERMS_INVALID","HIGH","Valid balance terms and nonnegative tolerance required",{"row":i}); continue
  residual=b["argon_in_mol"]-b["argon_out_mol"]-b["argon_accumulation_mol"]
  if abs(residual)>b["tolerance_mol"]: issue(out,"AR_BALANCE_RESIDUAL_HIGH","HIGH","Ar residual exceeds tolerance",{"row":i,"residual_mol":residual,"tolerance_mol":b["tolerance_mol"]})
def validate(data):
 data=dict(data); upstream=h2.validate(data); out=list(upstream.get("issues",[])); a=data.get("argon",{}); pol=a.get("policy",{})
 check_series(a.get("inventory_timeseries",[]),out,pol.get("max_gap_seconds")); check_composition(a.get("gas_composition",[]),pol,out)
 check_calibration(data.get("calibrations",{}),out,pol); inventory=derive_inventory(a.get("inventory_timeseries",[]),out)
 check_isotopes(a.get("isotope_ratios",[]),out); check_balance(a.get("mass_balance",[]),out)
 high=any(x["severity"] in ("HIGH","CRITICAL") for x in out); med=any(x["severity"]=="MEDIUM" for x in out)
 return {"engine":"N001_O2_CO2_H2_ARGON_INTEGRATED_VALIDATION_ENGINE","status":"HOLD" if high else ("PASS_WITH_WARNINGS" if med else "PASS"),"issues":out,"derived_ar_net_inventory_flux":inventory,"upstream_o2_co2_h2_status":upstream.get("status"),"summary":{"issue_count":len(out),"high":sum(x["severity"] in ("HIGH","CRITICAL") for x in out),"medium":sum(x["severity"]=="MEDIUM" for x in out)},"limitations":["Argon is not synthesized by ordinary biological metabolism; industrial air separation and isotope production/decay are distinct.","Net Ar inventory change is not gross source/sink flux.","Bulk Ar concentration and isotope ratios are distinct measurements.","K-Ar and 40Ar/39Ar age interpretation requires standards, corrections and closed-system assumptions.","PASS means configured data QC only, not purity, age, clinical benefit or safety certification.","Offline research QC only; no instrument control or operating instructions."]}
def main():
 p=argparse.ArgumentParser(); p.add_argument("input",type=Path); p.add_argument("--output",type=Path); x=p.parse_args()
 r=validate(json.loads(x.input.read_text(encoding="utf-8"))); s=json.dumps(r,indent=2,ensure_ascii=False)
 if x.output: x.output.write_text(s+"\n",encoding="utf-8")
 else: print(s)
 sys.exit(0 if r["status"] in ("PASS","PASS_WITH_WARNINGS") else 2)
if __name__=="__main__": main()
