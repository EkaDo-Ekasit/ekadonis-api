#!/usr/bin/env python3
"""Structural validator for the N-001 CYCLE-054 autonomic synthesis."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "research/autonomic/N001_CYCLE054_CONTINUOUS_ADAPTIVE_AUTONOMIC_MOVEMENT_2026-12-09.json"
ROOMS = [
    "01-genome-epigenome-atlas",
    "02-mitochondrial-peptide-atlas",
    "03-energy-ion-homeostasis",
    "04-organelle-vesicle-network",
    "05-organ-signal-network",
    "06-cell-time-aging-atlas",
]
ROOM_FILE = "CYCLE054_AUTONOMIC_DYNAMIC_EQUILIBRIUM_ADDENDUM_20261209.json"


def load(path):
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def validate():
    core = load(CORE)
    assert core["canonical_cycle"] == "N001-CYCLE-054"
    assert core["mode"] == "SIMULATION_ONLY"
    assert core["version"] == "NO_VERSION"
    assert core["rule"] == "ADD_MORE_NEVER_ERASE"
    assert core["title"].startswith("CONTINUOUS ADAPTIVE MOVEMENT PROTOCOL")
    assert len(core["model"]["layers"]) == 6
    assert "sympathetic pathways" in core["model"]["layers"][3]["outputs"]
    assert "parasympathetic pathways" in core["model"]["layers"][3]["outputs"]
    assert "enteric neural circuits" in core["model"]["layers"][4]["outputs"]
    assert "single universal autonomic balance number" in core["model"]["state_representation"]["prohibited"]
    assert "whole-body sympathetic/parasympathetic balance" in core["measurement_firewall"]["HRV"]
    assert core["governance"]["action_gate"] == "MINTRA_AND_ERA_GEMINI_PREAPPROVAL_REQUIRED_FOR_EACH_MOVEMENT_ACTION"
    assert len(core["source_register"]) >= 6
    for room in ROOMS:
        path = ROOT / "echo/heart/human-cell-time-organ-atlas" / room / ROOM_FILE
        addendum = load(path)
        assert addendum["canonical_cycle"] == "N001-CYCLE-054"
        assert addendum["mode"] == "SIMULATION_ONLY"
        assert addendum["version"] == "NO_VERSION"
        assert addendum["rule"] == "ADD_MORE_NEVER_ERASE"
        assert addendum["source_ids"]
    print("CYCLE-054 structural validation: PASS (structure/provenance fields only; no clinical or biological validation)")


if __name__ == "__main__":
    validate()
