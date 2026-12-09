#!/usr/bin/env python3
"""Offline structural audit only; does not validate science or clinical claims."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
ATLAS = ROOT / "echo/heart/human-cell-time-organ-atlas/09-large-intestine-atlas"


def load(name):
    with (ATLAS / name).open(encoding="utf-8") as stream:
        return json.load(stream)


def audit():
    errors = []
    cells = load("large-intestine-cell-atlas.json")
    anatomy = load("large-intestine-regional-anatomy.json")
    model = load("colonic-barrier-transport-motility.json")
    links = load("large-intestine-crosslinks.json")

    ids = [x.get("id") for x in cells.get("cell_populations", [])]
    if len(ids) != len(set(ids)) or any(not isinstance(x, str) or not x.startswith("LI-CELL-") for x in ids):
        errors.append("cell IDs must be unique and use LI-CELL namespace")
    if cells.get("species") != "Homo sapiens" or cells.get("mode") != "SIMULATION_ONLY":
        errors.append("cell atlas must declare Homo sapiens and SIMULATION_ONLY")
    if not all(x in cells.get("excluded_assumptions", []) for x in [
        "Paneth_cells_not_assumed_abundant_in_normal_adult_colon",
        "M_cells_not_uniformly_distributed",
        "stool_microbiome_not_equivalent_to_mucosa_associated_microbiome",
    ]):
        errors.append("cell atlas species/region/microbiome caveats missing")

    regions = anatomy.get("regions", [])
    expected = ["LI-REG-CECUM", "LI-REG-ASCENDING", "LI-REG-TRANSVERSE", "LI-REG-DESCENDING", "LI-REG-SIGMOID", "LI-REG-RECTUM", "LI-REG-ANAL-CANAL"]
    if [x.get("id") for x in regions] != expected:
        errors.append("large intestine regions must preserve anatomical sequence")
    if not any(x.get("id") == "LI-STRUCT-APPENDIX" for x in anatomy.get("associated_structures", [])):
        errors.append("appendix must be represented as associated, not colon segment")
    if len(anatomy.get("wall_layers", [])) != 4:
        errors.append("four wall layers required")
    if "no_villi_in_normal_colon" not in anatomy["wall_layers"][0].get("feature", ""):
        errors.append("normal colonic mucosa must not be modelled with villi")

    transport_ids = [x.get("id") for x in model.get("transport", [])]
    if len(transport_ids) != len(set(transport_ids)) or len(transport_ids) < 5:
        errors.append("transport IDs must be unique and cover absorption/secretion")
    motility_ids = [x.get("id") for x in model.get("motility", [])]
    if len(motility_ids) != len(set(motility_ids)) or len(motility_ids) < 5:
        errors.append("motility events must be distinct and uniquely identified")
    if len(model.get("barrier", {}).get("architecture", [])) != 2:
        errors.append("two-layer mucus barrier architecture required")

    link_ids = [x.get("id") for x in links.get("links", [])]
    targets = {x.get("to") for x in links.get("links", [])}
    expected_targets = {
        "01-genome-epigenome-atlas", "02-mitochondrial-peptide-atlas",
        "03-energy-ion-homeostasis", "04-organelle-vesicle-network",
        "05-organ-signal-network", "06-cell-time-aging-atlas",
        "07-liver-atlas", "08-esophagus-atlas",
    }
    if len(link_ids) != len(set(link_ids)) or targets != expected_targets:
        errors.append("cross-links must be unique and cover six rooms, liver and esophagus")
    if any(x.get("from") != "09-large-intestine-atlas" or not x.get("type") or not x.get("status") for x in links.get("links", [])):
        errors.append("cross-links require source, type and evidence status")
    return errors


if __name__ == "__main__":
    issues = audit()
    if issues:
        for issue in issues:
            print(f"FAIL: {issue}")
        raise SystemExit(1)
    print("PASS: large intestine atlas structure, regions, wall, barrier, transport and crosslinks")
    print("NOTE: structural audit only; no scientific or clinical validation")
