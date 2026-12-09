#!/usr/bin/env python3
"""Read-only structural validator for N001 CRP research integration."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MODULE=ROOT/"research/crp/CRP_SYSTEM.json"
REGISTRY=ROOT/"echo/heart/human-cell-time-organ-atlas/GLOBAL_CROSS_ROOM_REGISTRY.json"
def load(p):
    with p.open(encoding="utf-8") as f: return json.load(f)
def validate():
    m=load(MODULE); r=load(REGISTRY)
    assert m["schema"]=="N001_CRP_SYSTEM"
    assert m["mode"]=="SIMULATION_ONLY" and m["version"]=="NO_VERSION"
    assert m["rule"]=="ADD_MORE_NEVER_ERASE"
    assert m["identity_firewall"]["crp_is_mitochondrial_derived_peptide"] is False
    assert len(m["room_paths"])==6 and len(m["sources"])>=8
    ids={n["node_id"] for n in r["nodes"]}
    assert "N001:NODE:HS_CRP" in ids
    for n in m["nodes"]: assert n["node_id"] in ids
    for rel in m["relationships"]:
        assert f'N001:NODE:{rel["from"]}' in ids, rel
        assert f'N001:NODE:{rel["to"]}' in ids, rel
    source_ids={s["source_id"] for s in r["sources"]}
    assert set(s["source_id"] for s in m["sources"]).issubset(source_ids)
    for room in m["room_paths"]:
        p=ROOT/room["path"]; assert p.is_file()
        d=load(p); assert d["module_id"]==m["record_id"] and d["room_code"]==room["room_code"]
    assert r["crp_system_module"]["record_id"]==m["record_id"]
    print("CRP structure: PASS (repository structure only; no biological/analytical/clinical validation)")
if __name__=="__main__": validate()
