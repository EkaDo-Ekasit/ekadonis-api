#!/usr/bin/env python3
"""Offline structural checks; does not download data or execute genomics."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = [
    ROOT / "research/cardiac_genomics/CARDIAC_STAGE_EVIDENCE_REGISTER_2026-12-08.md",
    ROOT / "research/cardiac_genomics/GENOMIC_COORDINATE_JOIN_PROTOCOL_2026-12-08.md",
    ROOT / "docs/runtime/RUNTIME_MISMATCH_MIGRATION_PLAN_2026-12-08.md",
    ROOT / "docs/time_echo/TIME_DATA_ECHO_EVENT_SCHEMA_2026-12-08.md",
]

def main():
    for path in FILES:
        if not path.is_file() or path.stat().st_size == 0:
            raise SystemExit(f"FAIL missing/empty: {path.relative_to(ROOT)}")
    evidence = FILES[0].read_text(encoding="utf-8")
    coords = FILES[1].read_text(encoding="utf-8")
    runtime = FILES[2].read_text(encoding="utf-8")
    time_schema = FILES[3].read_text(encoding="utf-8")
    assert "Day-7 embryoid bodies" in evidence
    assert "Day-5 cardiac progenitor cells" in evidence
    assert "not interchangeable" in evidence
    assert "GSE79699" in evidence and "GSE81815" in evidence
    assert "mm9" in coords and "coordinate_system" in coords
    assert "cross_stage_merge=PROHIBITED" in coords
    assert "RUNTIME_TARGET=UNDECIDED" in runtime
    assert "SOURCE_OVERWRITE=PROHIBITED" in runtime
    assert "published_at" in time_schema and "retrieved_at" in time_schema
    assert "NO_VERSION" in time_schema
    print("PASS: 4 files present; stage split, coordinate gates, runtime hold and time semantics preserved")

if __name__ == "__main__":
    main()
