#!/usr/bin/env python3
"""Run AutoDock Vina against explicitly supplied, pre-prepared PDBQT inputs.

The amino-acid room is an archive/sequence annotation, NOT an independent
docking ligand. Docking requires a complete receptor, a ligand, and a defined
search box. This runner never downloads structures or modifies source files.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.598589+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations
import argparse
import json
from pathlib import Path
import importlib.metadata

def positive3(values):
    if len(values) != 3 or any(v <= 0 for v in values):
        raise argparse.ArgumentTypeError("expected three positive numbers")
    return values

def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--receptor", required=True, type=Path, help="prepared receptor PDBQT")
    p.add_argument("--ligand", required=True, type=Path, help="prepared ligand PDBQT")
    p.add_argument("--center", required=True, nargs=3, type=float, metavar=("X","Y","Z"))
    p.add_argument("--size", required=True, nargs=3, type=float, metavar=("SX","SY","SZ"))
    p.add_argument("--out", type=Path, default=Path("docked_poses.pdbqt"))
    p.add_argument("--exhaustiveness", type=int, default=8)
    p.add_argument("--poses", type=int, default=9)
    p.add_argument("--seed", type=int, default=0)
    a = p.parse_args()
    for f in (a.receptor, a.ligand):
        if not f.is_file():
            p.error(f"input file not found: {f}")
    if any(x <= 0 for x in a.size) or a.exhaustiveness < 1 or a.poses < 1:
        p.error("box sizes, exhaustiveness and poses must be positive")
    try:
        from vina import Vina
    except ImportError:
        p.error("AutoDock Vina Python package missing; install the official 'vina' package")
    v = Vina(sf_name="vina", seed=a.seed)
    v.set_receptor(str(a.receptor))
    v.set_ligand_from_file(str(a.ligand))
    v.compute_vina_maps(center=a.center, box_size=a.size)
    v.dock(exhaustiveness=a.exhaustiveness, n_poses=a.poses)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    v.write_poses(str(a.out), n_poses=a.poses, overwrite=True)
    manifest = {
        "engine": "AutoDock Vina",
        "engine_version": importlib.metadata.version("vina"),
        "scoring_function": "vina",
        "receptor": str(a.receptor),
        "ligand": str(a.ligand),
        "search_center_angstrom": a.center,
        "search_box_size_angstrom": a.size,
        "exhaustiveness": a.exhaustiveness,
        "requested_poses": a.poses,
        "seed": a.seed,
        "output": str(a.out),
        "status": "DOCKING_COMPLETED_BY_LOCAL_INVOCATION",
        "limitations": [
            "Input preparation/protonation and binding-site selection are external prerequisites.",
            "A Vina score is a scoring estimate, not experimental binding affinity.",
            "The amino-acid room label is sequence metadata, not a standalone docking target."
        ]
    }
    a.out.with_suffix(a.out.suffix + ".manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
