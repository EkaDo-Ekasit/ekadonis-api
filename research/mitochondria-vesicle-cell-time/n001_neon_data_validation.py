#!/usr/bin/env python3
"""N001 Neon extension composed with Argon -> Hydrogen -> O2/CO2 validation. Offline QC only."""
import argparse, importlib.util, json, math, sys
from datetime import datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("n001_argon",ROOT/"n001_argon_data_validation.py")
argon=importlib.util.module_from_spec(sp); sp.loader.exec_module(argon)
def finite(x): return isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x)
def issue(out,code,severity,message,evidence=None): out.append({"code":code,"severity":severity,"message":message,"evidence":evidence or {}})
def stamp(s):
 try:
  x=datetime.fromisoformat(str(s).replace("Z","+00:00")); return x if x.tzinfo else None
 except Exception: return None
def check_composition(rows,policy,out):
 if not isinstance(rows,list) or not rows: issue(out,"NE_GAS_COMPOSITION_MISSING","HIGH","Neon gas composition series missing"); return
 tol=(policy or {}).get("gas_fraction_sum_tolerance",0.02)
 for i,r in enumerate(rows):
  c=r.get("components") if isinstance(r,dict) else None
  if r.get("basis") not in ("wet","dry"): issue(out,"NE_GAS_BASIS_MISSING","HIGH","Declare wet or dry composition basis",{"row":i})
  if not isinstance(c,dict) or not c: issue(out,"NE_COMPONENTS_MISSING","HIGH","Named gas component fractions required",{"row":i}); continue
  if "Ne" not in c: issue(out,"NE_COMPONENT_MISSING","HIGH","Ne component must be explicit",{"row":i})
  if not all(finite(v) and 0<=v<=1 for v in c.values()): issue(out,"NE_FRACTION_INVALID","HIGH","Gas fractions must be finite in [0,1]",{"row":i}); continue
  if abs(sum(c.values())-1)>tol: issue(out,"NE_FRACTION_SUM","HIGH","Gas fractions do not close",{"row":i,"sum":sum(c.values()),"tolerance":tol})
def check_calibration(cals,out,policy):
 c=(cals or {}).get("Ne") or (cals or {}).get("neon")
 if not isinstance(c,dict): issue(out,"NE_CALIBRATION_MISSING","HIGH","Explicit neon calibration required"); return
 for k in ("instrument_id","standard_id","calibrated_at","points"):
  if not c.get(k): issue(out,"NE_CALIBRATION_PROVENANCE_MISSING","HIGH","Calibration missing "+k)
 pts=c.get("points",[])
 if not isinstance(pts,list) or len(pts)<2 or not all(isinstance(p,dict) and finite(p.get("reference")) and finite(p.get("observed")) for p in pts):
  issue(out,"NE_CALIBRATION_POINTS_INVALID","HIGH","At least two valid calibration points required"); return
 xs=[p["reference"] for p in pts]; ys=[p["observed"] for p in pts]; xm=sum(xs)/len(xs); ym=sum(ys)/len(ys); den=sum((x-xm)**2 for x in xs)
 if den<=0: issue(out,"NE_CALIBRATION_LEVELS_NOT_DISTINCT","HIGH","Reference levels must be distinct"); return
 slope=sum((x-xm)*(y-ym) for x,y in zip(xs,ys))/den; intercept=ym-slope*xm
 ss=sum((y-ym)**2 for y in ys); rr=sum((y-(slope*x+intercept))**2 for x,y in zip(xs,ys)); r2=1 if ss==0 and rr==0 else (0 if ss==0 else 1-rr/ss)
 c["computed_fit"]={"slope":slope,"intercept":intercept,"r_squared":r2}
 if r2<(policy or {}).get("min_calibration_r_squared",0.995): issue(out,"NE_CALIBRATION_R2_LOW","HIGH","Ne calibration fit below configured policy",c["computed_fit"])
def check_inventory(rows,out):
 R=8.31446261815324; groups={}
 if not rows: issue(out,"NE_INVENTORY_MISSING","HIGH","Ne inventory time series missing"); return []
 for i,r in enumerate(rows):
  try:
   y,p,v,t=(r[k] for k in ("ne_mole_fraction","total_pressure_pa","headspace_volume_m3","temperature_k"))
   if r.get("pressure_basis")!="absolute" or not all(finite(x) for x in (y,p,v,t)) or not 0<=y<=1 or min(p,v,t)<=0: raise ValueError("Require absolute pressure, valid Ne mole fraction, positive volume and temperature")
   n=y*p*v/(R*t)
   if "dissolved_ne_mol" in r:
    d=r["dissolved_ne_mol"]
    if not finite(d) or d<0: raise ValueError("dissolved_ne_mol must be measured nonnegative moles")
    n+=d
   sid=r.get("system_id") or r.get("sample_id"); ts=stamp(r.get("timestamp"))
   if not sid or ts is None: raise ValueError("Valid system/sample ID and timezone-aware timestamp required")
   groups.setdefault(sid,[]).append((ts,n))
  except Exception as e: issue(out,"NE_INVENTORY_ROW_INVALID","HIGH",str(e),{"row":i})
 result=[]
 for sid,items in groups.items():
  items.sort(key=lambda x:x[0])
  for (a,na),(b,nb) in zip(items,items[1:]):
   sec=(b-a).total_seconds()
   if sec>0: result.append({"system_id":sid,"start":a.isoformat(),"end":b.isoformat(),"net_inventory_change_mol":nb-na,"net_inventory_rate_mol_s":(nb-na)/sec,"interpretation":"NET_INVENTORY_CHANGE_ONLY_NOT_GROSS_SOURCE_OR_SINK"})
 return result
def check_isotopes(rows,out):
 if not rows: issue(out,"NE_ISOTOPE_DATA_MISSING","MEDIUM","No Ne isotope ratios supplied; bulk Ne QC remains separate"); return
 for i,r in enumerate(rows):
  for k in ("sample_id","method","instrument_id","timestamp","standard_id"):
   if not r.get(k): issue(out,"NE_ISOTOPE_PROVENANCE_MISSING","HIGH","Isotope record missing "+k,{"row":i})
  ratios=r.get("ratios",{})
  if not isinstance(ratios,dict) or not ratios: issue(out,"NE_ISOTOPE_RATIOS_MISSING","HIGH","Explicit isotope ratios required",{"row":i}); continue
  if not all(k in ratios for k in ("20Ne/21Ne","20Ne/22Ne")): issue(out,"NE_STABLE_ISOTOPE_SET_INCOMPLETE","HIGH","Report both 20Ne/21Ne and 20Ne/22Ne ratios",{"row":i})
  for k,v in ratios.items():
   if not finite(v) or v<=0: issue(out,"NE_ISOTOPE_RATIO_INVALID","HIGH","Isotope ratios must be positive finite",{"row":i,"ratio":k})
  for key,code in (("mass_bias_correction_applied","NE_MASS_BIAS_UNCONFIRMED"),("blank_correction_applied","NE_BLANK_CORRECTION_UNCONFIRMED"),("interference_correction_applied","NE_INTERFERENCE_CORRECTION_UNCONFIRMED")):
   if r.get(key) is not True: issue(out,code,"MEDIUM","Document isotope correction status",{"row":i})
  if not r.get("reference_composition"): issue(out,"NE_REFERENCE_COMPOSITION_MISSING","MEDIUM","Record atmospheric/reference isotope composition used")
def check_balance(rows,out):
 if not rows: issue(out,"NE_BALANCE_MISSING","HIGH","Ne mass balance missing"); return
 for i,b in enumerate(rows):
  keys=("neon_in_mol","neon_out_mol","neon_accumulation_mol","tolerance_mol")
  if b.get("system_boundary_defined") is not True or b.get("all_neon_streams_accounted") is not True: issue(out,"NE_BALANCE_BOUNDARY_UNDEFINED","HIGH","Complete system boundary and all Ne streams required",{"row":i}); continue
  if not all(finite(b.get(k)) for k in keys) or b["tolerance_mol"]<0: issue(out,"NE_BALANCE_TERMS_INVALID","HIGH","Valid balance terms and nonnegative tolerance required",{"row":i}); continue
  residual=b["neon_in_mol"]-b["neon_out_mol"]-b["neon_accumulation_mol"]
  if abs(residual)>b["tolerance_mol"]: issue(out,"NE_BALANCE_RESIDUAL_HIGH","HIGH","Ne residual exceeds configured tolerance",{"row":i,"residual_mol":residual,"tolerance_mol":b["tolerance_mol"]})
def validate(data):
 data=dict(data); upstream=argon.validate(data); out=list(upstream.get("issues",[])); n=data.get("neon",{}); pol=n.get("policy",{})
 check_composition(n.get("gas_composition",[]),pol,out); check_calibration(data.get("calibrations",{}),out,pol)
 inv=check_inventory(n.get("inventory_timeseries",[]),out); check_isotopes(n.get("isotope_ratios",[]),out); check_balance(n.get("mass_balance",[]),out)
 high=any(x["severity"] in ("HIGH","CRITICAL") for x in out); med=any(x["severity"]=="MEDIUM" for x in out)
 return {"engine":"N001_O2_CO2_H2_ARGON_NEON_INTEGRATED_VALIDATION_ENGINE","status":"HOLD" if high else ("PASS_WITH_WARNINGS" if med else "PASS"),"issues":out,"derived_ne_net_inventory_flux":inv,"upstream_argon_status":upstream.get("status"),"summary":{"issue_count":len(out),"high":sum(x["severity"] in ("HIGH","CRITICAL") for x in out),"medium":sum(x["severity"]=="MEDIUM" for x in out)},"limitations":["Neon is a monatomic noble element; ordinary chemistry and biology do not synthesize the element.","Industrial neon is recovered from air-separation streams and refined; separation is not elemental synthesis.","Nuclear production of specific neon isotopes is a distinct nuclear process and is not covered by this engine.","Bulk Ne concentration and 20Ne/21Ne/22Ne isotope ratios are distinct measurements.","Net Ne inventory change is not gross source/sink flux.","PASS means configured offline data QC only, not purity certification, process safety approval or geological age proof."]}
def main():
 p=argparse.ArgumentParser(); p.add_argument("input",type=Path); p.add_argument("--output",type=Path); a=p.parse_args()
 r=validate(json.loads(a.input.read_text(encoding="utf-8"))); s=json.dumps(r,indent=2,ensure_ascii=False)
 if a.output: a.output.write_text(s+"\n",encoding="utf-8")
 else: print(s)
 sys.exit(0 if r["status"] in ("PASS","PASS_WITH_WARNINGS") else 2)
if __name__=="__main__": main()
