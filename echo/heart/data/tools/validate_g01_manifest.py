#!/usr/bin/env python3
"""Offline structural validator for the G01 public dataset register.

This tool validates the local JSON manifest only. It does not download datasets,
inspect H5AD/CSV bytes, authenticate sources, or make biological claims.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "manifests" / "G01_PUBLIC_DATASET_REGISTER_2026-12-08.json"

def main() -> int:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    assert data["schema"] == "nebula.g01.public-dataset-register/1"
    assert data["species_firewall"]["cross_species"] == "HYPOTHESIS_ONLY"
    rows = data["datasets"]
    accessions = [row["accession"] for row in rows]
    assert len(accessions) == len(set(accessions)), "duplicate accession"
    assert {"GSE326326", "GSM9629291", "GSM9629316", "GSM9629329",
            "GSE325829", "GSE126398", "GSE126400"}.issubset(set(accessions))
    for row in rows:
        assert row.get("source"), f"missing source URL: {row.get('accession')}"
        assert row.get("status"), f"missing status: {row.get('accession')}"
    print(f"manifest_ok=true datasets={len(rows)}")
    print("data_bytes_downloaded=false")
    print("biological_analysis_performed=false")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
