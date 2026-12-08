#!/usr/bin/env python3
"""N001 compartment-aware C-H-O coupled flux research QC. Offline only."""
import argparse, importlib.util, json, math, sys
from datetime import datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("n001_carbon",ROOT/"n001_carbon_data_validation.py")
carbon=importlib.util.module_from_spec(sp); sp.loader.exec_module(carbon)

def finite(x):
    return isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x)
def issue(out,code,severity,message,evidence=None):
    out.append({"code":code,"severity":severity,"message":message,"evidence":evidence or {}})
def parse_time(x):
    try:
        t=datetime.fromisoformat(str(x).replace("Z","+00:00"))
        return t if t.tzinfo else None
    except Exception:
        return None

ALLOWED={"external","chloroplast_stroma","thylakoid_lumen","thylakoid_membrane","chloroplast_envelope","chloroplast_intermembrane_space","cytosol","mitochondrial_matrix","mitochondrial_intermembrane_space","mitochondrial_inner_membrane","peroxisome","vacuole","apoplast","extracellular_space","organism_biomass","soil","water_column","atmosphere","custom"}
FLUX={"co2_gross_fixation":("CO2","gross"),"co2_respiration":("CO2","gross"),"co2_photorespiration":("CO2","gross"),"o2_gross_evolution":("O2","gross"),"o2_gross_uptake":("O2","gross"),"h2_gross_production":("H2","gross"),"h2_gross_uptake":("H2","gross"),"proton_translocation":("H+","gross"),"atp_production":("ATP","gross"),"atp_consumption":("ATP","gross"),"nadph_production":("NADPH","gross"),"nadph_consumption":("NADPH","gross"),"carbon_export":("C_pool","net"),"carbon_storage_accumulation":("C_pool","net")}

def check_context(ctx,out):
    if not isinstance(ctx,dict):
        issue(out,"CHO_CONTEXT_MISSING","HIGH","organism_context required"); return
    for k in ("organism","system_type","photosynthesis_capable","pathway_scope"):
        if k not in ctx: issue(out,"CHO_CONTEXT_FIELD_MISSING","HIGH","organism_context missing "+k)
    if ctx.get("system_type")=="human_cell" and ctx.get("photosynthesis_capable") is True:
        issue(out,"CHO_SPECIES_FIREWALL","CRITICAL","Human cells are not oxygenic photosynthetic autotrophs")
    if ctx.get("system_type")=="human_cell" and ctx.get("pathway_scope") in ("CALVIN_BENSON_C3","OXYGENIC_PHOTOSYNTHESIS"):
        issue(out,"CHO_PATHWAY_SPECIES_MISMATCH","CRITICAL","Photosynthetic pathway assigned to human-cell system")
    if ctx.get("pathway_scope")=="OXYGENIC_PHOTOSYNTHESIS" and ctx.get("photosynthesis_capable") is not True:
        issue(out,"CHO_PHOTOSYNTHESIS_CAPABILITY_UNCONFIRMED","HIGH","Oxygenic photosynthesis requires a photosynthesis-capable system")

def check_compartments(rows,out):
    if not isinstance(rows,list) or not rows:
        issue(out,"CHO_COMPARTMENTS_MISSING","HIGH","Explicit compartment registry required"); return set()
    ids=set()
    for i,r in enumerate(rows):
        cid=r.get("compartment_id")
        if not cid: issue(out,"CHO_COMPARTMENT_ID_MISSING","HIGH","compartment_id required",{"row":i}); continue
        if cid in ids: issue(out,"CHO_COMPARTMENT_DUPLICATE","HIGH","Duplicate compartment_id",{"row":i})
        ids.add(cid)
        if r.get("compartment_type") not in ALLOWED: issue(out,"CHO_COMPARTMENT_TYPE_UNRECOGNIZED","MEDIUM","Use controlled compartment vocabulary or custom",{"row":i})
        if r.get("compartment_type")=="custom" and not r.get("definition"): issue(out,"CHO_CUSTOM_COMPARTMENT_UNDEFINED","MEDIUM","Custom compartment needs definition",{"row":i})
    return ids

def check_fluxes(rows,compartments,out):
    if not isinstance(rows,list) or not rows:
        issue(out,"CHO_FLUXES_MISSING","HIGH","Coupled C-H-O flux observations required"); return []
    groups={}; seen=set()
    for i,r in enumerate(rows):
        if not isinstance(r,dict): issue(out,"CHO_FLUX_ROW_INVALID","HIGH","Flux row must be object",{"row":i}); continue
        req=("timestamp","sample_id","window_id","compartment_id","flux_type","species","value","unit","method","interval_seconds","gross_or_net")
        missing=[k for k in req if r.get(k) is None or r.get(k)==""]
        if missing: issue(out,"CHO_FLUX_PROVENANCE_MISSING","HIGH","Flux record missing metadata",{"row":i,"missing":missing})
        if parse_time(r.get("timestamp")) is None: issue(out,"CHO_FLUX_TIMESTAMP_INVALID","HIGH","Timezone-aware ISO-8601 timestamp required",{"row":i})
        cid=r.get("compartment_id")
        if cid not in compartments: issue(out,"CHO_FLUX_COMPARTMENT_UNKNOWN","HIGH","Unknown compartment",{"row":i,"compartment_id":cid})
        if r.get("flux_type") not in FLUX: issue(out,"CHO_FLUX_TYPE_UNKNOWN","HIGH","Unknown flux type",{"row":i}); continue
        species,basis=FLUX[r["flux_type"]]
        if r.get("species")!=species: issue(out,"CHO_FLUX_SPECIES_MISMATCH","HIGH","Species does not match process type",{"row":i,"expected":species})
        if r.get("gross_or_net")!=basis: issue(out,"CHO_FLUX_GROSS_NET_MISMATCH","HIGH","Gross/net label conflicts with process definition",{"row":i,"expected":basis})
        if not finite(r.get("value")) or r["value"]<0: issue(out,"CHO_FLUX_VALUE_INVALID","HIGH","Flux magnitude must be finite and nonnegative",{"row":i}); continue
        if not finite(r.get("interval_seconds")) or r["interval_seconds"]<=0: issue(out,"CHO_INTERVAL_INVALID","HIGH","Positive integration interval required",{"row":i})
        if r.get("uncertainty") is not None and (not finite(r["uncertainty"]) or r["uncertainty"]<0): issue(out,"CHO_UNCERTAINTY_INVALID","HIGH","Uncertainty must be finite and nonnegative",{"row":i})
        key=(r.get("sample_id"),r.get("window_id"),cid,r.get("flux_type"),r.get("unit"))
        if key in seen: issue(out,"CHO_FLUX_DUPLICATE","HIGH","Duplicate sample/window/compartment/process/unit",{"row":i})
        seen.add(key)
        if all(r.get(k) is not None for k in ("sample_id","window_id","compartment_id","unit")):
            groups.setdefault((r["sample_id"],r["window_id"],cid,r["unit"]),{})[r["flux_type"]]=r["value"]
    derived=[]
    pairs=[("O2","o2_gross_evolution","o2_gross_uptake","net_o2_evolution"),("H2","h2_gross_production","h2_gross_uptake","net_h2_production"),("ATP","atp_production","atp_consumption","net_atp_availability"),("NADPH","nadph_production","nadph_consumption","net_nadph_availability")]
    for (sample,window,cid,unit),g in groups.items():
        for species,src,sink,label in pairs:
            if src in g and sink in g:
                derived.append({"sample_id":sample,"window_id":window,"compartment_id":cid,"species":species,"derived_quantity":label,"value":g[src]-g[sink],"unit":unit,"interpretation":"SIGNED_NET_OF_SEPARATELY_RECORDED_GROSS_PROCESS_RATES"})
        # CO2 net assimilation requires fixation plus both respiratory and photorespiratory losses.
        if all(k in g for k in ("co2_gross_fixation","co2_respiration","co2_photorespiration")):
            derived.append({"sample_id":sample,"window_id":window,"compartment_id":cid,"species":"CO2","derived_quantity":"net_co2_assimilation_after_respiration_and_photorespiration","value":g["co2_gross_fixation"]-g["co2_respiration"]-g["co2_photorespiration"],"unit":unit,"interpretation":"NET_OF_GROSS_FIXATION_MINUS_SEPARATELY_MEASURED_RESPIRATION_AND_PHOTORESPIRATION"})
    return derived

def check_inventories(rows,compartments,out,policy):
    if not isinstance(rows,list) or not rows:
        issue(out,"CHO_INVENTORY_MISSING","HIGH","Compartment-resolved C/H/O inventory time series required"); return []
    groups={}
    for i,r in enumerate(rows):
        cid=r.get("compartment_id"); t=parse_time(r.get("timestamp"))
        if cid not in compartments: issue(out,"CHO_INVENTORY_COMPARTMENT_UNKNOWN","HIGH","Unknown inventory compartment",{"row":i})
        if not r.get("sample_id") or t is None: issue(out,"CHO_INVENTORY_PROVENANCE_INVALID","HIGH","sample_id and timezone-aware timestamp required",{"row":i})
        vals={}
        for e in ("C","H","O"):
            v=r.get(e+"_mol_atoms")
            if not finite(v) or v<0: issue(out,"CHO_INVENTORY_ELEMENT_INVALID","HIGH","Nonnegative measured "+e+" mol-atom inventory required",{"row":i}); vals=None; break
            vals[e]=v
        if vals is not None and t is not None and cid in compartments: groups.setdefault((r["sample_id"],cid),[]).append((t,vals))
    derived=[]
    for (sample,cid),items in groups.items():
        items.sort(key=lambda x:x[0])
        for (ta,a),(tb,b) in zip(items,items[1:]):
            sec=(tb-ta).total_seconds()
            if sec<=0: issue(out,"CHO_INVENTORY_TIME_ORDER","HIGH","Inventory timestamps must strictly increase",{"sample_id":sample,"compartment_id":cid}); continue
            if policy.get("max_gap_seconds") and sec>policy["max_gap_seconds"]: issue(out,"CHO_INVENTORY_GAP","MEDIUM","Inventory interval exceeds configured gap",{"sample_id":sample,"compartment_id":cid,"gap_seconds":sec})
            for e in ("C","H","O"):
                derived.append({"sample_id":sample,"compartment_id":cid,"element":e,"start":ta.isoformat(),"end":tb.isoformat(),"net_inventory_change_mol_atoms":b[e]-a[e],"net_inventory_rate_mol_atoms_s":(b[e]-a[e])/sec,"interpretation":"NET_COMPARTMENT_POOL_CHANGE_NOT_GROSS_PRODUCTION_OR_UPTAKE"})
    return derived

def check_transfers(rows,compartments,out):
    if not isinstance(rows,list): issue(out,"CHO_TRANSFERS_INVALID","HIGH","transfers must be an array"); return
    for i,r in enumerate(rows):
        if not r.get("sample_id") or not r.get("window_id") or parse_time(r.get("timestamp")) is None: issue(out,"CHO_TRANSFER_PROVENANCE_MISSING","HIGH","Transfer requires sample, window and timezone-aware timestamp",{"row":i})
        a=r.get("from_compartment"); b=r.get("to_compartment")
        if a not in compartments and a!="external": issue(out,"CHO_TRANSFER_SOURCE_UNKNOWN","HIGH","Unknown source compartment",{"row":i,"from":a})
        if b not in compartments and b!="external": issue(out,"CHO_TRANSFER_DEST_UNKNOWN","HIGH","Unknown destination compartment",{"row":i,"to":b})
        if a==b: issue(out,"CHO_TRANSFER_SELF_LOOP","HIGH","Transfer endpoints must differ",{"row":i})
        atoms=r.get("transferred_mol_atoms")
        if not isinstance(atoms,dict) or not all(finite(atoms.get(e)) and atoms[e]>=0 for e in ("C","H","O")): issue(out,"CHO_TRANSFER_ATOM_COUNTS_INVALID","HIGH","Explicit nonnegative C/H/O atom quantities required; ambiguous formulas are not inferred",{"row":i})

def check_balances(rows,compartments,out):
    if not isinstance(rows,list) or not rows: issue(out,"CHO_COMPARTMENT_BALANCE_MISSING","HIGH","Per-compartment C/H/O balances required"); return
    for i,r in enumerate(rows):
        if r.get("compartment_id") not in compartments: issue(out,"CHO_BALANCE_COMPARTMENT_UNKNOWN","HIGH","Balance references unknown compartment",{"row":i})
        if r.get("system_boundary_defined") is not True or r.get("all_streams_accounted") is not True: issue(out,"CHO_BALANCE_BOUNDARY_INCOMPLETE","HIGH","Defined boundary and all streams required",{"row":i}); continue
        if r.get("element") not in ("C","H","O"): issue(out,"CHO_BALANCE_ELEMENT_INVALID","HIGH","Element must be C, H or O",{"row":i}); continue
        keys=("input_mol_atoms","output_mol_atoms","accumulation_mol_atoms","tolerance_mol_atoms")
        if not all(finite(r.get(k)) for k in keys) or r["tolerance_mol_atoms"]<0: issue(out,"CHO_BALANCE_TERMS_INVALID","HIGH","Finite terms and nonnegative tolerance required",{"row":i}); continue
        residual=r["input_mol_atoms"]-r["output_mol_atoms"]-r["accumulation_mol_atoms"]
        if abs(residual)>r["tolerance_mol_atoms"]: issue(out,"CHO_BALANCE_RESIDUAL_HIGH","HIGH","Elemental residual exceeds uncertainty tolerance",{"row":i,"element":r["element"],"residual_mol_atoms":residual,"tolerance_mol_atoms":r["tolerance_mol_atoms"]})

def check_calvin(rows,out,policy):
    if not isinstance(rows,list): issue(out,"CHO_BENCHMARKS_INVALID","HIGH","pathway_benchmarks must be array"); return
    tol=policy.get("calvin_relative_tolerance",0.20)
    for i,r in enumerate(rows):
        if r.get("pathway")!="CALVIN_BENSON_C3": issue(out,"CHO_BENCHMARK_PATHWAY_UNKNOWN","MEDIUM","No benchmark assumed for unregistered pathway",{"row":i}); continue
        co2,atp,nadph=(r.get("co2_fixed_mol"),r.get("atp_consumed_mol"),r.get("nadph_consumed_mol"))
        if not all(finite(x) and x>0 for x in (co2,atp,nadph)): issue(out,"CHO_BENCHMARK_TERMS_INVALID","HIGH","Positive measured CO2, ATP and NADPH required",{"row":i}); continue
        ra, rn=atp/co2,nadph/co2
        if abs(ra-3)/3>tol or abs(rn-2)/2>tol: issue(out,"CHO_CALVIN_STOICHIOMETRY_DEVIATION","MEDIUM","Measured ratios differ from idealized C3 benchmark; review photorespiration, alternative sinks, state and scope",{"row":i,"observed_atp_per_co2":ra,"observed_nadph_per_co2":rn,"reference_atp_per_co2":3,"reference_nadph_per_co2":2,"relative_tolerance":tol})

def check_protons(rows,out):
    if not isinstance(rows,list): issue(out,"CHO_PROTON_FLUX_INVALID","HIGH","proton_flux must be array"); return
    for i,r in enumerate(rows):
        if not finite(r.get("hplus_mol_s")) or r["hplus_mol_s"]<0: issue(out,"CHO_PROTON_FLUX_VALUE_INVALID","HIGH","Measured nonnegative H+ mol/s required",{"row":i})
        if not r.get("from_compartment") or not r.get("to_compartment") or not r.get("method"): issue(out,"CHO_PROTON_FLUX_PROVENANCE_MISSING","HIGH","H+ transfer requires source, destination and method",{"row":i})
        if r.get("converted_to_h2") is True: issue(out,"CHO_HPLUS_H2_CONFLATION","CRITICAL","H+ translocation is not H2 gas production; direct molecular H2 evidence is required",{"row":i})

def validate(data):
    upstream=carbon.validate(dict(data)); out=list(upstream.get("issues",[])); ch=data.get("cho",{}); policy=ch.get("policy",{})
    check_context(ch.get("organism_context",{}),out)
    compartments=check_compartments(ch.get("compartments",[]),out)
    flux=check_fluxes(ch.get("flux_timeseries",[]),compartments,out)
    inventory=check_inventories(ch.get("inventory_timeseries",[]),compartments,out,policy)
    check_transfers(ch.get("transfers",[]),compartments,out)
    check_balances(ch.get("compartment_balances",[]),compartments,out)
    check_calvin(ch.get("pathway_benchmarks",[]),out,policy)
    check_protons(ch.get("proton_flux",[]),out)
    high=any(x["severity"] in ("HIGH","CRITICAL") for x in out); med=any(x["severity"]=="MEDIUM" for x in out)
    return {"engine":"N001_CARBON_HYDROGEN_OXYGEN_COUPLED_FLUX_ENGINE","status":"HOLD" if high else ("PASS_WITH_WARNINGS" if med else "PASS"),"issues":out,"upstream_status":upstream.get("status"),"derived_coupled_net_flux":flux,"derived_compartment_inventory_change":inventory,"summary":{"issue_count":len(out),"high_or_critical":sum(x["severity"] in ("HIGH","CRITICAL") for x in out),"medium":sum(x["severity"]=="MEDIUM" for x in out)},"limitations":["Gross CO2 fixation, respiration/photorespiration and net exchange are distinct.","Gross O2 evolution and O2 uptake are distinct; no universal O2:CO2 ratio is assumed.","H2 molecular gas flux is distinct from H+ translocation and proton-motive force.","ATP and NADPH are separate energy/reducing-equivalent currencies.","Idealized C3 benchmark is 3 ATP and 2 NADPH per CO2 fixed; not universal for C4, CAM, microbial or nonphotosynthetic systems.","Compartment inventory change is not gross production, uptake or transfer.","C/H/O balance requires explicit atom counts and complete boundaries; ambiguous protonation states are not guessed.","Human cells do not perform oxygenic photosynthesis or Calvin-cycle autotrophy.","PASS means configured QC only, not pathway operation, causality or completeness.","Offline research QC only; no instrument control."]}
def main():
    p=argparse.ArgumentParser(); p.add_argument("input",type=Path); p.add_argument("--output",type=Path); a=p.parse_args()
    result=validate(json.loads(a.input.read_text(encoding="utf-8"))); s=json.dumps(result,indent=2,ensure_ascii=False)
    if a.output: a.output.write_text(s+"\n",encoding="utf-8")
    else: print(s)
    sys.exit(0 if result["status"] in ("PASS","PASS_WITH_WARNINGS") else 2)
if __name__=="__main__": main()
