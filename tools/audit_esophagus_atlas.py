#!/usr/bin/env python3
"""Offline structural audit for the N001 human esophagus atlas.
Checks schema-adjacent JSON shape, unique IDs, human species labels,
four wall layers, regional muscle gradient and typed room cross-links.
It does not validate scientific truth, clinical validity or causality.
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
ATLAS = ROOT / "echo/heart/human-cell-time-organ-atlas/08-esophagus-atlas"


def load(name):
    with (ATLAS / name).open(encoding="utf-8") as stream:
        return json.load(stream)


def audit():
    errors = []
    cells = load("esophagus-cell-atlas.json")
    anatomy = load("esophagus-wall-and-regional-anatomy.json")
    motility = load("esophagus-swallowing-motility-model.json")
    links = load("esophagus-crosslinks.json")

    cell_ids = [item.get("id") for item in cells.get("cell_populations", [])]
    if len(cell_ids) != len(set(cell_ids)):
        errors.append("duplicate cell population IDs")
    if any(not isinstance(value, str) or not value.startswith("ESO-CELL-") for value in cell_ids):
        errors.append("invalid cell population ID namespace")
    if cells.get("species") != "Homo sapiens" or cells.get("mode") != "SIMULATION_ONLY":
        errors.append("cell atlas must declare human species and SIMULATION_ONLY")

    layers = anatomy.get("wall_layers", [])
    if [item.get("order") for item in layers] != [1, 2, 3, 4]:
        errors.append("wall layers must be ordered 1 through 4")
    if len({item.get("id") for item in layers}) != 4:
        errors.append("wall layer IDs must be unique")
    if not any("adventitia_most_of_length" in item.get("components", []) for item in layers):
        errors.append("outer covering must preserve adventitia distinction")

    regions = anatomy.get("regional_muscle", [])
    if len(regions) != 3 or [item.get("id") for item in regions] != [
        "ESO-REGION-UPPER", "ESO-REGION-MIDDLE", "ESO-REGION-LOWER"
    ]:
        errors.append("upper, middle and lower muscle regions must be represented")
    if [item.get("dominant_muscle") for item in regions] != [
        "striated_skeletal", "mixed_striated_and_smooth", "smooth"
    ]:
        errors.append("regional muscle gradient is invalid")

    event_ids = [item.get("id") for item in motility.get("sequence", [])]
    if len(event_ids) != len(set(event_ids)) or len(event_ids) < 4:
        errors.append("motility sequence IDs must be unique and contain core events")
    if motility.get("secondary_peristalsis", {}).get("id") in event_ids:
        errors.append("secondary peristalsis must remain a distinct event")

    link_ids = [item.get("id") for item in links.get("links", [])]
    if len(link_ids) != len(set(link_ids)):
        errors.append("duplicate cross-link IDs")
    expected = {
        "01-genome-epigenome-atlas",
        "02-mitochondrial-peptide-atlas",
        "03-energy-ion-homeostasis",
        "04-organelle-vesicle-network",
        "05-organ-signal-network",
        "06-cell-time-aging-atlas",
        "07-liver-atlas",
    }
    targets = {item.get("to") for item in links.get("links", [])}
    if targets != expected:
        errors.append("cross-links must cover six shared rooms plus Liver Atlas")
    if any(item.get("from") != "08-esophagus-atlas" or not item.get("type") or not item.get("status") for item in links.get("links", [])):
        errors.append("each cross-link needs the correct source, type and evidence status")

    if not cells.get("safeguards") or not anatomy.get("modeling_rules"):
        errors.append("required species and anatomy safeguards missing")
    return errors


if __name__ == "__main__":
    issues = audit()
    if issues:
        for issue in issues:
            print(f"FAIL: {issue}")
        raise SystemExit(1)
    print("PASS: esophagus atlas JSON, IDs, four wall layers, muscle gradient and cross-room links")
    print("NOTE: structural audit only; no scientific or clinical validation")
