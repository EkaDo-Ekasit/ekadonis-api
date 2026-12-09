#!/usr/bin/env python3
"""Structural-only validator for N-001 lymphatic pathway package."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
MODULE=ROOT/"research/lymphatic/LYMPHATIC_PATHWAY_SYSTEM_2026-12-09.json"
REGISTRY=ROOT/"echo/heart/human-cell-time-organ-atlas/GLOBAL_CROSS_ROOM_REGISTRY.json"
ROOMS=[
 "echo/heart/human-cell-time-organ-atlas/01-genome-epigenome-atlas/LYMPHATIC_CROSSLINKS_20261209.json",
 "echo/heart/human-cell-time-organ-atlas/02-mitochondrial-peptide-atlas/LYMPHATIC_CROSSLINKS_20261209.json",
 "echo/heart/human-cell-time-organ-atlas/03-energy-ion-homeostasis/LYMPHATIC_CROSSLINKS_20261209.json",
 "echo/heart/human-cell-time-organ-atlas/04-organelle-vesicle-network/LYMPHATIC_CROSSLINKS_20261209.json",
 "echo/heart/human-cell-time-organ-atlas/05-organ-signal-network/LYMPHATIC_CROSSLINKS_20261209.json",
 "echo/heart/human-cell-time-organ-atlas/06-cell-time-aging-atlas/LYMPHATIC_CROSSLINKS_20261209.json",
]
def load(p): return json.loads(p.read_text(encoding="utf-8"))
def validate():
 m=load(MODULE); g=load(REGISTRY)
 assert m["mode"]=="SIMULATION_ONLY" and m["version"]=="NO_VERSION"
 assert len(m["sources"])>=5 and len(m["nodes"])>=15 and len(m["relationships"])>=12
 assert len(ROOMS)==6 and len(m["room_paths"])==6
 node_ids={n["node_id"] for n in g["nodes"]}
 node_ids.update(n["node_id"] for n in m["nodes"])
 source_ids={s["source_id"] for s in g["sources"]}
 source_ids.update(s["source_id"] for s in m["sources"])
 for n in m["nodes"]:
  assert set(n["source_id"]).issubset(source_ids)
 for rel in m["relationships"]:
  assert rel["from_node_id"] in node_ids
  assert set(rel["to_node_ids"]).issubset(node_ids)
  assert set(rel["source_id"]).issubset(source_ids)
 for i,p in enumerate(ROOMS,1):
  x=load(ROOT/p)
  assert x["room_code"]==f"{i:02d}"
  assert x["module_id"]==m["module_id"]
  assert x["mode"]=="SIMULATION_ONLY" and x["version"]=="NO_VERSION"
  assert len(x["nodes"])>0
  assert set(x["source_ids"]).issubset(source_ids)
 assert any(x["canonical_label"].startswith("LYMPHATIC_CARGO_NOT_AUTOMATICALLY") for x in m["nodes"])
 assert "LYMPHATIC_CARGO_NOT_AUTOMATICALLY_EXTRACELLULAR_VESICLE_CARGO" in [x["canonical_label"] for x in m["nodes"]]
 return True
if __name__=="__main__":
 validate()
 print("N001_LYMPHATIC_PATHWAY_STRUCTURAL_VALIDATION=PASS")
