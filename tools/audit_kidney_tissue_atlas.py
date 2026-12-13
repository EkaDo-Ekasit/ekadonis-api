import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "echo/heart/human-cell-time-organ-atlas/10-kidney-atlas"

def load(name):
    with (BASE / name).open(encoding="utf-8") as f:
        return json.load(f)

def audit():
    errors = []
    cells = load("kidney-cell-atlas.json")
    anatomy = load("kidney-regional-anatomy.json")
    physiology = load("glomerular-barrier-nephron-physiology.json")
    vascular = load("renal-vascular-interstitium-immune.json")
    links = load("kidney-crosslinks.json")

    ids = [x.get("id") for x in cells.get("populations", [])]
    if len(ids) != len(set(ids)) or len(ids) < 10:
        errors.append("cell population IDs must be unique and include >=10 populations")
    if cells.get("species") != "Homo sapiens" or cells.get("mode") != "SIMULATION_ONLY":
        errors.append("human species and SIMULATION_ONLY required")
    if len(anatomy.get("regions", [])) < 6:
        errors.append("regional anatomy incomplete")
    if not {"renal_corpuscle", "proximal_tubule_S1_S2_S3", "thick_ascending_limb", "distal_convoluted_tubule", "collecting_duct_cortical_outer_medullary_inner_medullary"}.issubset(set(anatomy.get("nephron_segments", []))):
        errors.append("required nephron segments missing")
    barrier = physiology.get("glomerular_filtration_barrier", [])
    if not {"fenestrated_glomerular_endothelium_and_glycocalyx", "glomerular_basement_membrane", "podocyte_foot_processes_and_slit_diaphragm"}.issubset({x.get("layer") for x in barrier}):
        errors.append("glomerular filtration barrier layers incomplete")
    segments = {x.get("segment") for x in physiology.get("nephron_transport", [])}
    if not {"proximal_tubule", "thick_ascending_limb", "distal_convoluted_tubule", "collecting_duct"}.issubset(segments):
        errors.append("nephron transport segments incomplete")
    if len(vascular.get("microvascular_beds", [])) < 3 or len(vascular.get("interstitial_components", [])) < 3:
        errors.append("vascular/interstitial compartments incomplete")
    targets = {x.get("to") for x in links.get("links", [])}
    expected = {f"{i:02d}-{name}" for i, name in [
        (1,"genome-epigenome-atlas"),(2,"mitochondrial-peptide-atlas"),
        (3,"energy-ion-homeostasis"),(4,"organelle-vesicle-network"),
        (5,"organ-signal-network"),(6,"cell-time-aging-atlas"),
        (7,"liver-atlas"),(8,"esophagus-atlas"),(9,"large-intestine-atlas")]}
    if targets != expected:
        errors.append("cross-links must cover six shared rooms and three prior organ atlases")
    if any(x.get("from") != "10-kidney-atlas" or not x.get("type") or not x.get("status") for x in links.get("links", [])):
        errors.append("cross-links require source, type and status")
    return errors

if __name__ == "__main__":
    issues = audit()
    if issues:
        for item in issues:
            print("FAIL:", item)
        raise SystemExit(1)
    print("PASS: kidney cell, anatomy, barrier, nephron, vascular and cross-link structure")
    print("NOTE: structural audit only; no scientific or clinical validation")
