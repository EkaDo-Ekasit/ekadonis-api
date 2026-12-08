"""N001 Erbium-68 reference metadata validator; no physical synthesis or lab control."""
import json
from pathlib import Path

def validate_dataset(dataset):
    issues=[]
    element=dataset.get("element",{})
    if element.get("symbol")!="Er" or element.get("atomic_number")!=68:
        issues.append("ER68_IDENTITY_MISMATCH")
    isotopes=dataset.get("natural_isotopes")
    if not isinstance(isotopes,list) or len(isotopes)!=6:
        issues.append("ER68_ISOTOPE_SET_INCOMPLETE")
        return {"status":"HOLD","issues":issues}
    nums=[x.get("mass_number") for x in isotopes]
    masses=[x.get("atomic_mass_u") for x in isotopes]
    abundances=[x.get("abundance_percent") for x in isotopes]
    if nums!=[162,164,166,167,168,170]:
        issues.append("ER68_ISOTOPE_MASS_NUMBERS_INVALID")
    if not all(isinstance(x,(int,float)) and x>0 for x in masses) or masses!=sorted(masses):
        issues.append("ER68_ISOTOPE_MASS_ORDER_INVALID")
    if not all(isinstance(x,(int,float)) and 0<=x<=100 for x in abundances):
        issues.append("ER68_ABUNDANCE_VALUE_INVALID")
    elif abs(sum(abundances)-100.0)>0.05:
        issues.append("ER68_ABUNDANCE_SUM_OUT_OF_TOLERANCE")
    if any(not x.get("source_id") for x in isotopes):
        issues.append("ER68_ISOTOPE_PROVENANCE_MISSING")
    return {"status":"PASS" if not issues else "HOLD","issues":issues,
            "isotope_count":len(isotopes),"abundance_sum_percent":sum(x for x in abundances if isinstance(x,(int,float)))}

def validate_synthetic_case(case):
    if case.get("is_synthetic") is not True or not str(case.get("id","")).startswith("SYNTH-"):
        return {"status":"HOLD","issues":["SYNTHETIC_LABEL_OR_ID_MISSING"]}
    if "abundance_percent" in case:
        vals=case["abundance_percent"]
        if len(vals)!=6 or abs(sum(vals)-100.0)>0.05:
            return {"status":"HOLD","issues":["SYNTHETIC_ABUNDANCE_PROPERTY_FAILED"]}
    if "atomic_masses_u" in case:
        vals=case["atomic_masses_u"]
        if len(vals)!=6 or vals!=sorted(vals):
            return {"status":"HOLD","issues":["SYNTHETIC_MASS_ORDER_PROPERTY_FAILED"]}
    return {"status":"PASS","issues":[]}

if __name__=="__main__":
    root=Path(__file__).resolve().parent
    data=json.loads((root/"ER68_REFERENCE_DATASET.json").read_text())
    print(json.dumps({"reference":validate_dataset(data),
      "synthetic":[{"id":x["id"],**validate_synthetic_case(x)} for x in data["synthetic_test_data"]]},indent=2))
