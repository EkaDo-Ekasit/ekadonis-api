"""Small, explicit mutation-testing gate for critical Noble Gas guard invariants."""
from pathlib import Path
import types

ROOT = Path(__file__).resolve().parent

def load_mutated(path, module_name, old, new):
    source = (ROOT / path).read_text(encoding="utf-8")
    if old not in source:
        raise RuntimeError("Mutation anchor not found: " + old)
    mutated = source.replace(old, new, 1)
    module = types.ModuleType(module_name)
    exec(compile(mutated, str(ROOT / path), "exec"), module.__dict__)
    return module

def run_mutations():
    killed = []
    survived = []

    guard_path = "n001_noble_gas_anomaly_guard.py"
    guard = load_mutated(guard_path, "mutant_boundary",
        "return value > limit and not isclose(value, limit, rel_tol=1e-12, abs_tol=0.0)",
        "return value >= limit")
    try:
        assert guard.check_inventory_balance({
            "boundary_defined": True, "all_streams_accounted": True,
            "measured_inflow_mol": 10, "measured_outflow_mol": 9,
            "measured_accumulation_mol": 0.9, "tolerance_mol": 0.1}) == []
        survived.append("MUT_BOUNDARY_GT_TO_GTE")
    except AssertionError:
        killed.append("MUT_BOUNDARY_GT_TO_GTE")

    guard = load_mutated(guard_path, "mutant_interference",
        "if record.get(\"interference_detected\") is True:",
        "if False:")
    try:
        issues = guard.check_isotope_interference({
            "interference_detected": True, "interfering_species": "SYNTH-X",
            "affected_mz": 22, "correction_method": None,
            "correction_validated": False})
        assert any(x["code"] == "NG_ISOTOPE_INTERFERENCE_UNRESOLVED" for x in issues)
        survived.append("MUT_DISABLE_INTERFERENCE_BRANCH")
    except AssertionError:
        killed.append("MUT_DISABLE_INTERFERENCE_BRANCH")

    router_path = "n001_noble_gas_hold_router.py"
    router = load_mutated(router_path, "mutant_hold_router",
        '"promotion_allowed":False,',
        '"promotion_allowed":True,')
    try:
        result = router.propagate_hold({
            "event_id": "SYNTH-MUTANT", "origin_room": "03",
            "reason_code": "SYNTHETIC", "source_id": "SYNTH-SOURCE",
            "status": "HOLD", "promotion_allowed": False})
        assert all(not x["promotion_allowed"] for x in result["hold_receipts"])
        survived.append("MUT_HOLD_PROMOTION_FLAG")
    except AssertionError:
        killed.append("MUT_HOLD_PROMOTION_FLAG")

    return {"mutants_total": len(killed) + len(survived),
            "killed": killed, "survived": survived,
            "mutation_score": len(killed) / (len(killed) + len(survived))
                if killed or survived else 1.0,
            "status": "PASS" if not survived and killed else "HOLD"}

if __name__ == "__main__":
    import json
    result = run_mutations()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["status"] == "PASS" else 1)
