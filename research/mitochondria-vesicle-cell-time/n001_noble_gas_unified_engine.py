#!/usr/bin/env python3
"""N001 Noble Gas Unified Engine: He-Ne-Ar, four independent evidence layers.
Offline research data-QC only. No instrument control or plant operating instructions.
"""
import argparse, copy, importlib.util, json, math, sys
from datetime import datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("n001_neon",ROOT/"n001_neon_data_validation.py")
neon=importlib.util.module_from_spec(sp); sp.loader.exec_module(neon)
sp_guard=importlib.util.spec_from_file_location("n001_ng_anomaly_guard",ROOT/"n001_noble_gas_anomaly_guard.py")
anomaly_guard=importlib.util.module_from_spec(sp_guard); sp_guard.loader.exec_module(anomaly_guard)
sp_hold=importlib.util.spec_from_file_location("n001_ng_hold_router",ROOT/"n001_noble_gas_hold_router.py")
hold_router=importlib.util.module_from_spec(sp_hold); sp_hold.loader.exec_module(hold_router)
GASES=("He","Ne","Ar")
ISOTOPE_RATIOS={"He":("3He/4He",),"Ne":("20Ne/22Ne","21Ne/22Ne"),"Ar":("40Ar/36Ar","38Ar/36Ar")}
R=8.31446261815324
def finite(x): return isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x)
def issue(out,code,severity,message,evidence=None): out.append({"code":code,"severity":severity,"message":message,"evidence":evidence or {}})
def stamp(s):
 try:
  x=datetime.fromisoformat(str(s).replace("Z","+00:00")); return x if x.tzinfo else None
 except Exception: return None
def check_bulk(rows,policy,out):
 if not isinstance(rows,list) or not rows: issue(out,"NG_BULK_COMPOSITION_MISSING","HIGH","No bulk gas composition records supplied"); return
 tol=(policy or {}).get("gas_fraction_sum_tolerance",0.005)
 for i,row in enumerate(rows):
  if not isinstance(row,dict): issue(out,"NG_BULK_ROW_INVALID","HIGH","Composition row must be an object",{"row":i}); continue
  if row.get("basis") not in ("wet","dry"): issue(out,"NG_BULK_BASIS_MISSING","HIGH","Declare wet or dry gas composition basis",{"row":i})
  c=row.get("components")
  if not isinstance(c,dict) or not c: issue(out,"NG_BULK_COMPONENTS_MISSING","HIGH","Named component mole fractions required",{"row":i}); continue
  missing=[g for g in GASES if g not in c]
  if missing: issue(out,"NG_BULK_NOBLE_GAS_MISSING","HIGH","Explicit He, Ne and Ar fractions required",{"row":i,"missing":missing})
  if not all(finite(v) and 0<=v<=1 for v in c.values()): issue(out,"NG_BULK_FRACTION_INVALID","HIGH","All component mole fractions must be finite and within [0,1]",{"row":i}); continue
  total=sum(c.values())
  if abs(total-1)>tol: issue(out,"NG_BULK_FRACTION_CLOSURE","HIGH","Gas composition fractions do not close to unity",{"row":i,"sum":total,"tolerance":tol})
  if not row.get("sample_id") or stamp(row.get("timestamp")) is None: issue(out,"NG_BULK_PROVENANCE_MISSING","HIGH","Composition needs sample_id and timezone-aware timestamp",{"row":i})
def check_calibrations(cals,policy,out):
 if not isinstance(cals,dict): issue(out,"NG_CALIBRATIONS_MISSING","HIGH","Calibration dictionary missing"); return
 for gas in GASES:
  c=cals.get(gas)
  if not isinstance(c,dict): issue(out,"NG_CALIBRATION_MISSING","HIGH","Explicit calibration required for "+gas,{"gas":gas}); continue
  missing=[k for k in ("instrument_id","standard_id","calibrated_at","points") if not c.get(k)]
  if missing: issue(out,"NG_CALIBRATION_PROVENANCE_MISSING","HIGH","Calibration provenance incomplete",{"gas":gas,"missing":missing})
  if stamp(c.get("calibrated_at")) is None: issue(out,"NG_CALIBRATION_TIME_INVALID","HIGH","Calibration timestamp must be timezone-aware ISO-8601",{"gas":gas})
  pts=c.get("points",[])
  if not isinstance(pts,list) or len(pts)<2 or not all(isinstance(p,dict) and finite(p.get("reference")) and finite(p.get("observed")) for p in pts):
   issue(out,"NG_CALIBRATION_POINTS_INVALID","HIGH","At least two finite calibration points required",{"gas":gas}); continue
  xs=[p["reference"] for p in pts]; ys=[p["observed"] for p in pts]; xm=sum(xs)/len(xs); ym=sum(ys)/len(ys); den=sum((x-xm)**2 for x in xs)
  if den<=0: issue(out,"NG_CALIBRATION_LEVELS_NOT_DISTINCT","HIGH","Calibration reference levels must differ",{"gas":gas}); continue
  slope=sum((x-xm)*(y-ym) for x,y in zip(xs,ys))/den; intercept=ym-slope*xm
  ss=sum((y-ym)**2 for y in ys); rr=sum((y-(slope*x+intercept))**2 for x,y in zip(xs,ys)); r2=1 if ss==0 and rr==0 else (0 if ss==0 else 1-rr/ss)
  c["computed_fit"]={"slope":slope,"intercept":intercept,"r_squared":r2}
  if r2<(policy or {}).get("min_calibration_r_squared",0.995): issue(out,"NG_CALIBRATION_FIT_LOW","HIGH","Calibration fit below configured policy",{"gas":gas,"r_squared":r2})
def check_isotopes(rows,out):
 if not isinstance(rows,list) or not rows: issue(out,"NG_ISOTOPE_DATA_MISSING","MEDIUM","No noble-gas isotope records; bulk composition remains a separate evidence layer"); return
 for i,row in enumerate(rows):
  if not isinstance(row,dict): issue(out,"NG_ISOTOPE_ROW_INVALID","HIGH","Isotope record must be an object",{"row":i}); continue
  gas=row.get("gas")
  if gas not in GASES: issue(out,"NG_ISOTOPE_GAS_INVALID","HIGH","Isotope gas must be He, Ne or Ar",{"row":i}); continue
  for k in ("sample_id","method","instrument_id","standard_id"):
   if not row.get(k): issue(out,"NG_ISOTOPE_PROVENANCE_MISSING","HIGH","Isotope record missing "+k,{"row":i,"gas":gas})
  if stamp(row.get("timestamp")) is None: issue(out,"NG_ISOTOPE_TIME_INVALID","HIGH","Isotope timestamp must be timezone-aware ISO-8601",{"row":i,"gas":gas})
  ratios=row.get("ratios")
  if not isinstance(ratios,dict): issue(out,"NG_ISOTOPE_RATIOS_MISSING","HIGH","Isotope ratio dictionary required",{"row":i,"gas":gas}); continue
  for key in ISOTOPE_RATIOS[gas]:
   if not finite(ratios.get(key)) or ratios[key]<=0: issue(out,"NG_ISOTOPE_RATIO_MISSING_OR_INVALID","HIGH","Required positive finite isotope ratio missing",{"row":i,"gas":gas,"ratio":key})
  for key in ("mass_bias_correction_applied","blank_correction_applied","interference_correction_applied"):
   if row.get(key) is not True: issue(out,"NG_ISOTOPE_CORRECTION_UNCONFIRMED","MEDIUM","Document isotope correction status",{"row":i,"gas":gas,"correction":key})
  if not row.get("reference_composition"): issue(out,"NG_ISOTOPE_REFERENCE_MISSING","MEDIUM","Record the reference isotope composition used",{"row":i,"gas":gas})
def derive_inventory(rows,out):
 groups={}
 if not isinstance(rows,list) or not rows: issue(out,"NG_INVENTORY_MISSING","HIGH","PVT inventory time series missing"); return []
 for i,row in enumerate(rows):
  try:
   p,v,t,z=(row[k] for k in ("total_pressure_pa","headspace_volume_m3","temperature_k","compressibility_factor"))
   if row.get("pressure_basis")!="absolute" or not all(finite(x) for x in (p,v,t,z)) or min(p,v,t,z)<=0: raise ValueError("Require absolute pressure and positive P, V, T and compressibility factor Z")
   mf=row.get("mole_fractions")
   if not isinstance(mf,dict): raise ValueError("mole_fractions dictionary required")
   if not all(g in mf and finite(mf[g]) and 0<=mf[g]<=1 for g in GASES): raise ValueError("Measured He, Ne and Ar mole fractions required")
   if not row.get("sample_id") or stamp(row.get("timestamp")) is None: raise ValueError("Timezone-aware timestamp and sample_id required")
   sid=row.get("system_id") or row["sample_id"]; dissolved=row.get("dissolved_mol_by_species",{})
   for gas in GASES:
    d=dissolved.get(gas,0)
    if not finite(d) or d<0: raise ValueError("Dissolved "+gas+" amount must be measured nonnegative mol")
   for gas in GASES:
    n=mf[gas]*p*v/(z*R*t)+dissolved.get(gas,0)
    groups.setdefault((sid,gas),[]).append((stamp(row["timestamp"]),n))
  except Exception as e: issue(out,"NG_INVENTORY_ROW_INVALID","HIGH",str(e),{"row":i})
 derived=[]
 for (sid,gas),items in groups.items():
  items.sort(key=lambda x:x[0])
  for (a,na),(b,nb) in zip(items,items[1:]):
   seconds=(b-a).total_seconds()
   if seconds<=0: issue(out,"NG_INVENTORY_TIME_ORDER","HIGH","Inventory timestamps must increase per system and gas",{"system_id":sid,"gas":gas}); continue
   derived.append({"system_id":sid,"gas":gas,"start":a.isoformat(),"end":b.isoformat(),"net_inventory_change_mol":nb-na,"net_inventory_rate_mol_s":(nb-na)/seconds,"interpretation":"NET_INVENTORY_CHANGE_ONLY_NOT_GROSS_SOURCE_OR_SINK"})
 return derived
def check_recovery(rows,out):
 derived=[]
 if not isinstance(rows,list) or not rows: issue(out,"NG_RECOVERY_DATA_MISSING","HIGH","Recovery performance records missing; no recovery efficiency can be inferred"); return derived
 for i,row in enumerate(rows):
  gas=row.get("gas")
  if gas not in GASES: issue(out,"NG_RECOVERY_GAS_INVALID","HIGH","Recovery gas must be He, Ne or Ar",{"row":i}); continue
  req=("feed_species_mol","product_species_mol","tail_species_mol","measured_loss_species_mol","species_accumulation_mol","tolerance_mol")
  if row.get("system_boundary_defined") is not True or row.get("all_species_streams_accounted") is not True: issue(out,"NG_RECOVERY_BOUNDARY_UNDEFINED","HIGH","Define boundary and account for every species stream",{"row":i,"gas":gas}); continue
  if not all(finite(row.get(k)) for k in req) or any(row[k]<0 for k in req): issue(out,"NG_RECOVERY_TERMS_INVALID","HIGH","Recovery terms must be finite nonnegative moles and tolerance",{"row":i,"gas":gas}); continue
  feed=row["feed_species_mol"]
  if feed<=0: issue(out,"NG_RECOVERY_FEED_ZERO","HIGH","Positive feed species moles required",{"row":i,"gas":gas}); continue
  residual=feed-row["product_species_mol"]-row["tail_species_mol"]-row["measured_loss_species_mol"]-row["species_accumulation_mol"]
  recovery=row["product_species_mol"]/feed
  if recovery>1+1e-12: issue(out,"NG_RECOVERY_RATIO_ABOVE_ONE","HIGH","Calculated recovery exceeds 100%; inspect stream basis or measurement",{"row":i,"gas":gas,"recovery_fraction":recovery})
  if abs(residual)>row["tolerance_mol"]: issue(out,"NG_RECOVERY_BALANCE_RESIDUAL","HIGH","Species balance residual exceeds uncertainty tolerance",{"row":i,"gas":gas,"residual_mol":residual,"tolerance_mol":row["tolerance_mol"]})
  purity=row.get("product_mole_fraction")
  if not finite(purity) or not 0<=purity<=1: issue(out,"NG_PRODUCT_PURITY_INVALID","HIGH","Product mole fraction must be measured in [0,1]",{"row":i,"gas":gas})
  energy=row.get("energy_input_kwh")
  derived.append({"gas":gas,"sample_id":row.get("sample_id"),"recovery_fraction":recovery,"recovery_percent":100*recovery,"product_purity_mole_fraction":purity if finite(purity) else None,"species_balance_residual_mol":residual,"specific_energy_kwh_per_recovered_mol":energy/row["product_species_mol"] if finite(energy) and energy>=0 and row["product_species_mol"]>0 else None,"interpretation":"MOLAR_SPECIES_RECOVERY_NOT_ENERGY_EFFICIENCY; PRODUCT_PURITY_IS_SEPARATE"})
 return derived
def validate(data):
 d=copy.deepcopy(data); n=d.get("noble_gases",{}); pol=n.get("policy",{}); issues=[]
 check_bulk(n.get("bulk_composition",[]),pol,issues)
 check_calibrations(d.get("calibrations",{}),pol,issues)
 isotopes=check_isotopes(n.get("isotope_signature",[]),issues)
 inventory=derive_inventory(n.get("inventory_timeseries",[]),issues)
 recovery=check_recovery(n.get("recovery_performance",[]),issues)
 anomaly_result=None
 if isinstance(d.get("anomaly_suite"),dict):
  anomaly_result=anomaly_guard.validate_anomaly_suite(d["anomaly_suite"])
  for result in anomaly_result.get("results",[]):
   issues.extend(result.get("issues",[]))
  if anomaly_result.get("status")!="PASS":
   issue(issues,"NG_ANOMALY_SUITE_EXPECTATION_FAILED","HIGH","Injected anomaly suite did not detect every expected fault")
 upstream_result=None
 if d.get("run_upstream_validation") is True:
  upstream=neon.validate(d); upstream_result={"status":upstream.get("status"),"engine":upstream.get("engine"),"issue_count":len(upstream.get("issues",[]))}
  issues.extend(upstream.get("issues",[]))
 elif d.get("run_upstream_validation") is not False:
  issue(issues,"NG_UPSTREAM_FLAG_MISSING","HIGH","Set run_upstream_validation explicitly true or false")
 else: issue(issues,"NG_UPSTREAM_NOT_RUN","MEDIUM","Existing O2/CO2/H2/Argon/Neon chain not run for this isolated noble-gas QC invocation")
 high=any(x["severity"] in ("HIGH","CRITICAL") for x in issues); medium=any(x["severity"]=="MEDIUM" for x in issues)
 hold_propagation=None
 if high:
  first=next(x for x in issues if x["severity"] in ("HIGH","CRITICAL"))
  hold_event={"event_id":"N001-NOBLE-GAS-HOLD-"+str((d.get("anomaly_suite") or {}).get("suite_id","DATA-QC")),
   "origin_room":"03","reason_code":first["code"],"source_id":d.get("source_id") or "UNKNOWN_SOURCE",
   "status":"HOLD","promotion_allowed":False,"lineage":["N001_NOBLE_GAS_UNIFIED_ENGINE"]}
  hold_propagation=hold_router.propagate_hold(hold_event)
 return {"engine":"N001_NOBLE_GAS_UNIFIED_ENGINE","status":"HOLD" if high else ("PASS_WITH_WARNINGS" if medium else "PASS"),"mode":"OFFLINE_RESEARCH_DATA_QC","gas_order":list(GASES),"layers":{"bulk_gas":{"records":len(n.get("bulk_composition",[]))},"isotope_signature":{"records":len(n.get("isotope_signature",[]))},"inventory":{"records":len(n.get("inventory_timeseries",[])),"derived_net_inventory_intervals":len(inventory)},"recovery_efficiency":{"records":len(n.get("recovery_performance",[])),"derived_recovery_results":len(recovery)}},"derived_net_inventory_change":inventory,"derived_recovery_efficiency":recovery,"upstream_chain":upstream_result,"anomaly_suite":anomaly_result,"hold_propagation":hold_propagation,"issues":issues,"summary":{"issue_count":len(issues),"high":sum(x["severity"] in ("HIGH","CRITICAL") for x in issues),"medium":sum(x["severity"]=="MEDIUM" for x in issues)},"limitations":["He, Ne and Ar are distinct species with separate isotope systems and reference materials.","Reference isotope ratios are context-specific; natural, geological, cosmogenic, nucleogenic and processed samples may differ.","Bulk mole fraction, isotope signature, PVT inventory, molar recovery, product purity and energy intensity are distinct metrics.","PVT inventory uses n_i=y_i P V/(Z R T); Z must be supplied, and dissolved amounts are included only when measured.","Net inventory change is not gross source or sink flux.","Molar recovery is product target-species moles divided by feed target-species moles; it is not energy efficiency or product purity.","Upstream chain is composed only when run_upstream_validation=true and the complete upstream input contract is provided.","PASS means configured offline data QC only; it is not gas certification, process safety approval, isotope-source proof or geological age determination."]}
def main():
 p=argparse.ArgumentParser(); p.add_argument("input",type=Path); p.add_argument("--output",type=Path); a=p.parse_args()
 result=validate(json.loads(a.input.read_text(encoding="utf-8"))); rendered=json.dumps(result,indent=2,ensure_ascii=False)
 if a.output: a.output.write_text(rendered+"\n",encoding="utf-8")
 else: print(rendered)
 sys.exit(0 if result["status"] in ("PASS","PASS_WITH_WARNINGS") else 2)
if __name__=="__main__": main()
