#!/usr/bin/env python3
"""N001 Carbon validation extension composed with O2/CO2/H2/Ar QC.
Offline research QC only; no instrument control or process operating instructions."""
import argparse, importlib.util, json, math, sys
from datetime import datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("n001_argon",ROOT/"n001_argon_data_validation.py")
argon=importlib.util.module_from_spec(sp); sp.loader.exec_module(argon)

def finite(x):
    return isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x)
def issue(out,code,severity,message,evidence=None):
    out.append({"code":code,"severity":severity,"message":message,"evidence":evidence or {}})
def parse_time(value):
    try:
        d=datetime.fromisoformat(str(value).replace("Z","+00:00"))
        return d if d.tzinfo else None
    except Exception:
        return None

def check_carbon_calibrations(rows,out,policy):
    if not isinstance(rows,list) or not rows:
        issue(out,"C_CALIBRATION_MISSING","HIGH","Carbon analyzer calibration records are required"); return set()
    valid=set()
    threshold=(policy or {}).get("min_calibration_r_squared",0.995)
    for i,cal in enumerate(rows):
        for k in ("calibration_id","instrument_id","method","standard_id","calibrated_at","points"):
            if not cal.get(k): issue(out,"C_CALIBRATION_PROVENANCE_MISSING","HIGH","Carbon calibration missing "+k,{"row":i})
        if parse_time(cal.get("calibrated_at")) is None:
            issue(out,"C_CALIBRATION_TIME_INVALID","HIGH","Calibration time must be timezone-aware ISO-8601",{"row":i})
        pts=cal.get("points",[])
        if not isinstance(pts,list) or len(pts)<2 or not all(isinstance(x,dict) and finite(x.get("reference")) and finite(x.get("observed")) for x in pts):
            issue(out,"C_CALIBRATION_POINTS_INVALID","HIGH","At least two finite reference/observed calibration points required",{"row":i}); continue
        xs=[x["reference"] for x in pts]; ys=[x["observed"] for x in pts]
        xm=sum(xs)/len(xs); ym=sum(ys)/len(ys); den=sum((x-xm)**2 for x in xs)
        if den<=0:
            issue(out,"C_CALIBRATION_LEVELS_NOT_DISTINCT","HIGH","Calibration reference levels must be distinct",{"row":i}); continue
        slope=sum((x-xm)*(y-ym) for x,y in zip(xs,ys))/den; intercept=ym-slope*xm
        ss=sum((y-ym)**2 for y in ys); rr=sum((y-(slope*x+intercept))**2 for x,y in zip(xs,ys))
        r2=1.0 if ss==0 and rr==0 else (0.0 if ss==0 else 1-rr/ss)
        cal["computed_fit"]={"slope":slope,"intercept":intercept,"r_squared":r2}
        if r2<threshold: issue(out,"C_CALIBRATION_R2_LOW","HIGH","Carbon calibration fit below configured threshold",{"row":i,"r_squared":r2,"threshold":threshold})
        elif cal.get("calibration_id"): valid.add(cal["calibration_id"])
    return valid

def check_carbon_flux(rows,out,policy,calibration_ids=None):
    if not isinstance(rows,list) or not rows:
        issue(out,"C_FLUX_MISSING","HIGH","Carbon flux time series is required"); return
    allowed={"gross_fixation","net_exchange","respiration","dissolved_inorganic_carbon_change","organic_carbon_accumulation","carbon_export"}
    seen=set()
    for i,r in enumerate(rows):
        if not isinstance(r,dict):
            issue(out,"C_FLUX_ROW_INVALID","HIGH","Carbon flux row must be an object",{"row":i}); continue
        for k in ("timestamp","sample_id","flux_type","value","unit","method","calibration_id","carbon_basis"):
            if r.get(k) is None or r.get(k)=="":
                issue(out,"C_FLUX_PROVENANCE_MISSING","HIGH","Carbon flux record missing "+k,{"row":i})
        t=parse_time(r.get("timestamp"))
        if t is None: issue(out,"C_FLUX_TIMESTAMP_INVALID","HIGH","Timezone-aware ISO-8601 timestamp required",{"row":i})
        if r.get("flux_type") not in allowed:
            issue(out,"C_FLUX_TYPE_UNRECOGNIZED","HIGH","Flux type must distinguish gross fixation, net exchange, respiration and pool changes",{"row":i,"flux_type":r.get("flux_type")})
        if not finite(r.get("value")): issue(out,"C_FLUX_VALUE_INVALID","HIGH","Flux value must be finite numeric",{"row":i})
        if r.get("gross_or_net") not in ("gross","net","not_applicable"):
            issue(out,"C_GROSS_NET_UNDECLARED","HIGH","Declare gross/net basis; gross fixation is not net ecosystem removal",{"row":i})
        elif r.get("flux_type")=="gross_fixation" and r.get("gross_or_net")!="gross":
            issue(out,"C_GROSS_NET_MISMATCH","HIGH","gross_fixation must be explicitly labelled gross, not net",{"row":i})
        if r.get("carbon_basis") not in ("mol_C","mol_CO2_equivalent","g_C","kg_C","umol_C"):
            issue(out,"C_FLUX_BASIS_INVALID","HIGH","Declare an explicit carbon amount basis",{"row":i})
        if r.get("calibration_status") not in ("valid","not_required_with_justification"):
            issue(out,"C_FLUX_CALIBRATION_UNCONFIRMED","MEDIUM","Calibration status must be supported by instrument record",{"row":i})
        if calibration_ids is not None and r.get("calibration_id") not in calibration_ids:
            issue(out,"C_FLUX_CALIBRATION_ID_UNRESOLVED","HIGH","Flux calibration_id does not resolve to a carbon calibration record",{"row":i,"calibration_id":r.get("calibration_id")})
        if t is not None and r.get("sample_id"):
            key=(r["sample_id"],t,r.get("flux_type"))
            if key in seen: issue(out,"C_FLUX_DUPLICATE","HIGH","Duplicate sample/time/flux-type record",{"row":i})
            seen.add(key)

def check_inventory(rows,out,policy):
    if not isinstance(rows,list) or not rows:
        issue(out,"C_INVENTORY_MISSING","HIGH","Time-resolved carbon inventory is required"); return []
    groups={}
    for i,r in enumerate(rows):
        try:
            sid=r.get("system_id") or r.get("sample_id")
            t=parse_time(r.get("timestamp"))
            n=r.get("carbon_inventory_mol_atoms")
            if not sid or t is None or not finite(n) or n<0:
                raise ValueError("system/sample ID, timezone-aware timestamp and nonnegative measured mol C atoms required")
            if r.get("carbon_basis")!="mol_C_atoms":
                raise ValueError("carbon_basis must be mol_C_atoms")
            groups.setdefault(sid,[]).append((t,n))
        except Exception as e:
            issue(out,"C_INVENTORY_ROW_INVALID","HIGH",str(e),{"row":i})
    derived=[]
    for sid,items in groups.items():
        items.sort(key=lambda x:x[0])
        for (ta,na),(tb,nb) in zip(items,items[1:]):
            sec=(tb-ta).total_seconds()
            if sec<=0:
                issue(out,"C_INVENTORY_TIME_ORDER","HIGH","Carbon inventory timestamps must strictly increase",{"system_id":sid})
                continue
            if policy.get("max_gap_seconds") and sec>policy["max_gap_seconds"]:
                issue(out,"C_INVENTORY_TIME_GAP","MEDIUM","Carbon inventory interval exceeds configured maximum",{"system_id":sid,"gap_seconds":sec})
            derived.append({"system_id":sid,"start":ta.isoformat(),"end":tb.isoformat(),"net_inventory_change_mol_C":nb-na,"net_inventory_rate_mol_C_s":(nb-na)/sec,"interpretation":"NET_POOL_CHANGE_ONLY_NOT_GROSS_FIXATION_OR_REMOVAL"})
    return derived

def check_isotopes(rows,out):
    if not isinstance(rows,list) or not rows:
        issue(out,"C13_TRACER_MISSING","MEDIUM","No carbon isotope tracing data supplied; bulk carbon QC remains separate"); return
    for i,r in enumerate(rows):
        for k in ("sample_id","timestamp","method","instrument_id","reference_material","tracer_species"):
            if not r.get(k): issue(out,"C13_PROVENANCE_MISSING","HIGH","13C record missing "+k,{"row":i})
        if parse_time(r.get("timestamp")) is None: issue(out,"C13_TIMESTAMP_INVALID","HIGH","Timezone-aware isotope sample timestamp required",{"row":i})
        if r.get("tracer_species") not in ("13CO2","13C_bicarbonate","13C_substrate","natural_abundance"):
            issue(out,"C13_TRACER_SPECIES_INVALID","HIGH","Tracer species must be explicit",{"row":i})
        for k in ("atom_fraction_13C","baseline_atom_fraction_13C"):
            if k in r and (not finite(r[k]) or not 0<=r[k]<=1):
                issue(out,"C13_ATOM_FRACTION_INVALID","HIGH","13C atom fractions must be within [0,1]",{"row":i,"field":k})
        if "delta13C_permil" in r and not finite(r["delta13C_permil"]):
            issue(out,"C13_DELTA_INVALID","HIGH","delta13C must be finite per mil",{"row":i})
        if r.get("delta13C_permil") is not None and r.get("delta_scale") not in ("VPDB","VPDB-LSVEC"):
            issue(out,"C13_DELTA_SCALE_MISSING","HIGH","Declare VPDB or VPDB-LSVEC scale for delta13C values",{"row":i})
        if r.get("mass_bias_correction_applied") is not True:
            issue(out,"C13_MASS_BIAS_UNCONFIRMED","MEDIUM","Mass-bias correction status must be documented",{"row":i})
        if r.get("blank_correction_applied") is not True:
            issue(out,"C13_BLANK_UNCONFIRMED","MEDIUM","Blank correction status must be documented",{"row":i})
        if "baseline_atom_fraction_13C" not in r:
            issue(out,"C13_BASELINE_MISSING","HIGH","No baseline atom fraction: source attribution/enrichment cannot be established",{"row":i})

def check_materials(rows,out):
    if rows is None: return
    if not isinstance(rows,list):
        issue(out,"C_MATERIALS_INVALID","HIGH","material_characterization must be an array"); return
    allowed={"graphite","carbon_black","graphene","diamond","biochar","carbonate_mineral","organic_biomass","other"}
    for i,r in enumerate(rows):
        if not r.get("sample_id") or not r.get("method") or not r.get("product_form"):
            issue(out,"C_MATERIAL_PROVENANCE_MISSING","HIGH","Material sample, method and product form required",{"row":i})
        if r.get("product_form") not in allowed:
            issue(out,"C_MATERIAL_FORM_UNRECOGNIZED","MEDIUM","Use controlled product-form vocabulary or map to other",{"row":i})
        f=r.get("carbon_mass_fraction")
        if f is not None and (not finite(f) or not 0<=f<=1):
            issue(out,"C_MATERIAL_CARBON_FRACTION_INVALID","HIGH","Carbon mass fraction must be in [0,1]",{"row":i})
        if r.get("basis") not in ("dry","wet"):
            issue(out,"C_MATERIAL_BASIS_MISSING","MEDIUM","Declare dry or wet basis",{"row":i})

def check_mass_balance(rows,out):
    if not isinstance(rows,list) or not rows:
        issue(out,"C_MASS_BALANCE_MISSING","HIGH","Carbon elemental mass-balance records are required"); return
    for i,b in enumerate(rows):
        req=("carbon_in_mol_atoms","carbon_out_mol_atoms","carbon_accumulation_mol_atoms","tolerance_mol_atoms")
        if b.get("system_boundary_defined") is not True or b.get("all_carbon_streams_accounted") is not True:
            issue(out,"C_BOUNDARY_UNDEFINED","HIGH","Declare complete system boundary and all carbon-bearing streams",{"row":i}); continue
        if not all(finite(b.get(k)) for k in req) or b["tolerance_mol_atoms"]<0:
            issue(out,"C_BALANCE_TERMS_INVALID","HIGH","Valid carbon in/out/accumulation and nonnegative tolerance required",{"row":i}); continue
        residual=b["carbon_in_mol_atoms"]-b["carbon_out_mol_atoms"]-b["carbon_accumulation_mol_atoms"]
        if abs(residual)>b["tolerance_mol_atoms"]:
            issue(out,"C_BALANCE_RESIDUAL_HIGH","HIGH","Carbon balance residual exceeds declared uncertainty tolerance",{"row":i,"residual_mol_atoms":residual,"tolerance_mol_atoms":b["tolerance_mol_atoms"]})

def check_removal(rows,out):
    if rows is None: return []
    if not isinstance(rows,list):
        issue(out,"C_REMOVAL_RECORDS_INVALID","HIGH","removal_accounting must be an array"); return []
    derived=[]
    for i,r in enumerate(rows):
        req=("project_id","system_boundary_defined","baseline_method","gross_co2_removed_t","lifecycle_emissions_co2e_t","leakage_co2e_t","storage_pathway","monitoring_plan")
        missing=[k for k in req if r.get(k) is None or r.get(k)==""]
        if missing:
            issue(out,"C_REMOVAL_ACCOUNTING_INCOMPLETE","HIGH","Removal accounting missing required fields",{"row":i,"missing":missing}); continue
        vals=[r[k] for k in ("gross_co2_removed_t","lifecycle_emissions_co2e_t","leakage_co2e_t")]
        if not all(finite(x) and x>=0 for x in vals):
            issue(out,"C_REMOVAL_VALUES_INVALID","HIGH","Removal quantities must be finite and nonnegative",{"row":i}); continue
        if r["system_boundary_defined"] is not True:
            issue(out,"C_REMOVAL_BOUNDARY_UNDEFINED","HIGH","Removal accounting requires explicit system boundary",{"row":i}); continue
        if r.get("permanence_monitoring_confirmed") is not True:
            issue(out,"C_PERMANENCE_UNVERIFIED","MEDIUM","Storage permanence and reversal monitoring are not confirmed",{"row":i})
        net=r["gross_co2_removed_t"]-r["lifecycle_emissions_co2e_t"]-r["leakage_co2e_t"]
        derived.append({"project_id":r["project_id"],"net_removal_claim_candidate_co2e_t":net,"status":"ACCOUNTING_CANDIDATE_NOT_VERIFIED_CREDIT","formula":"gross_CO2_removed - lifecycle_emissions_CO2e - leakage_CO2e","limitations":["Baseline additionality, storage duration, reversal liability, uncertainty and independent verification remain separate gates."]})
    return derived

def validate(data):
    data=dict(data)
    upstream=argon.validate(data)
    out=list(upstream.get("issues",[]))
    c=data.get("carbon",{})
    policy=c.get("policy",{})
    calibration_ids=check_carbon_calibrations(c.get("calibrations",[]),out,policy)
    check_carbon_flux(c.get("flux_timeseries",[]),out,policy,calibration_ids)
    inventory=check_inventory(c.get("inventory_timeseries",[]),out,policy)
    check_isotopes(c.get("isotope_tracing",[]),out)
    check_materials(c.get("material_characterization"),out)
    check_mass_balance(c.get("mass_balance",[]),out)
    removal=check_removal(c.get("removal_accounting"),out)
    high=any(x["severity"] in ("HIGH","CRITICAL") for x in out)
    medium=any(x["severity"]=="MEDIUM" for x in out)
    return {"engine":"N001_O2_CO2_H2_ARGON_CARBON_INTEGRATED_VALIDATION_ENGINE",
      "status":"HOLD" if high else ("PASS_WITH_WARNINGS" if medium else "PASS"),
      "issues":out,"derived_carbon_net_inventory_change":inventory,
      "derived_removal_accounting_candidates":removal,
      "upstream_status":upstream.get("status"),
      "summary":{"issue_count":len(out),"high":sum(x["severity"] in ("HIGH","CRITICAL") for x in out),"medium":sum(x["severity"]=="MEDIUM" for x in out)},
      "limitations":["Carbon fixation transfers existing carbon atoms from CO2 into organic molecules; it does not create the element carbon.","Carbon mineralization stores carbon in carbonate minerals and is not elemental carbon production.","Human cells do not perform oxygenic photosynthesis or net autotrophic CO2 fixation; bicarbonate handling is not equivalent to autotrophy.","Gross fixation, respiration, net ecosystem exchange, pool accumulation and export are distinct fluxes.","13C enrichment/source attribution requires baseline, reference materials, matrix and correction metadata.","Net inventory change is not gross fixation or durable atmospheric removal.","A net-removal candidate is not a verified carbon credit; baseline, additionality, lifecycle emissions, leakage, permanence, reversal, uncertainty and independent verification are separate.","Material characterization is product-specific; carbon mass fraction is not proof of structure, purity or performance.","A PASS is configured data QC only, not biological mechanism, permanence, safety or certification.","Offline research QC only; no instrument control or industrial operating instructions."]}
def main():
    p=argparse.ArgumentParser(); p.add_argument("input",type=Path); p.add_argument("--output",type=Path); a=p.parse_args()
    result=validate(json.loads(a.input.read_text(encoding="utf-8")))
    rendered=json.dumps(result,indent=2,ensure_ascii=False)
    if a.output: a.output.write_text(rendered+"\n",encoding="utf-8")
    else: print(rendered)
    sys.exit(0 if result["status"] in ("PASS","PASS_WITH_WARNINGS") else 2)
if __name__=="__main__": main()
