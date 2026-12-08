#!/usr/bin/env python3
"""Offline structural audit for the N001 Liver Knowledge Atlas.

This checks JSON syntax, stable IDs, cross-link endpoints and source references.
It does not validate biological truth, clinical validity, or scientific causality.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ATLAS = ROOT / "echo/heart/human-cell-time-organ-atlas/07-liver-atlas"


def load(name: str):
    with (ATLAS / name).open(encoding="utf-8") as f:
        return json.load(f)


def audit() -> list[str]:
    errors: list[str] = []
    cells = load("liver-cell-atlas.json")
    flow = load("liver-zonation-flow-model.json")
    links = load("liver-crosslinks.json")

    cell_ids = [x.get("id") for x in cells.get("cells", [])]
    if len(cell_ids) != len(set(cell_ids)):
        errors.append("duplicate cell IDs")
    if any(not isinstance(x, str) or not x.startswith("LIV-CELL-") for x in cell_ids):
        errors.append("invalid cell ID namespace")
    if cells.get("species") != "Homo sapiens":
        errors.append("cell atlas species must be explicit Homo sapiens")
    if cells.get("mode") != "SIMULATION_ONLY":
        errors.append("cell atlas mode must remain SIMULATION_ONLY")

    structure_ids = {x.get("id") for x in flow.get("structures", [])}
    zone_ids = [x.get("id") for x in flow.get("zones", [])]
    if len(zone_ids) != len(set(zone_ids)):
        errors.append("duplicate zone IDs")
    if not {"LIV-ZONE-1", "LIV-ZONE-2", "LIV-ZONE-3"}.issubset(set(zone_ids)):
        errors.append("zone 1/2/3 must all be represented")

    flow_ids = [x.get("id") for x in flow.get("flows", [])]
    if len(flow_ids) != len(set(flow_ids)):
        errors.append("duplicate flow IDs")
    directions = {x.get("id"): x.get("direction") for x in flow.get("flows", [])}
    if directions.get("LIV-FLOW-BLOOD") != "PORTAL_TO_CENTRAL":
        errors.append("blood flow direction missing or invalid")
    if directions.get("LIV-FLOW-BILE") != "TOWARD_PORTAL_TRACT_DUCTS":
        errors.append("bile flow direction missing or invalid")

    link_ids = [x.get("id") for x in links.get("links", [])]
    if len(link_ids) != len(set(link_ids)):
        errors.append("duplicate cross-link IDs")
    expected_rooms = {
        "01-genome-epigenome-atlas",
        "02-mitochondrial-peptide-atlas",
        "03-energy-ion-homeostasis",
        "04-organelle-vesicle-network",
        "05-organ-signal-network",
        "06-cell-time-aging-atlas",
    }
    linked_rooms = {x.get("to") for x in links.get("links", [])}
    if linked_rooms != expected_rooms:
        errors.append("cross-room links must cover exactly the six existing rooms")
    if any(x.get("status") is None for x in links.get("links", [])):
        errors.append("each cross-link needs an evidence/status label")
    if any(x.get("from") != "07-liver-atlas" or x.get("to") not in expected_rooms for x in links.get("links", [])):
        errors.append("cross-link endpoints must resolve to the Liver Atlas and one existing room")
    if not structure_ids.issubset({x.get("id") for x in flow.get("structures", [])}):
        errors.append("invalid structure IDs")
    if cells.get("safeguards") is None or not flow.get("modeling_rules"):
        errors.append("required safeguard rules missing")

    return errors


if __name__ == "__main__":
    issues = audit()
    if issues:
        for issue in issues:
            print(f"FAIL: {issue}")
        raise SystemExit(1)
    print("PASS: liver atlas JSON structure, IDs, flow directions and six-room cross-links")
    print("NOTE: this is a structural audit only, not scientific or clinical validation")
