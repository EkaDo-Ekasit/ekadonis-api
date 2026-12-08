#!/usr/bin/env python3
"""Offline, read-only integrity audit for the NEBULA N-001 retrospective layer."""
from __future__ import annotations
import json
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "docs/retrospective/RETROSPECTIVE_SYSTEM_UPGRADE_INDEX_2026-12-08.md",
    "docs/retrospective/HISTORICAL_INTEGRATION_MAP_2026-12-08.md",
    "architecture/RETROSPECTIVE_INTEGRATION_ARCHITECTURE_2026-12-08.md",
    "docs/retrospective/TECHNICAL_DEBT_REGISTER_2026-12-08.md",
    "npc/rooms/C1_C6_RETROSPECTIVE_UPGRADE_MATRIX_2026-12-08.md",
    "portable/NEBULA_RETROSPECTIVE_UPGRADE_CAPSULE_2026-12-08.txt",
    "research/evidence/105_SOURCE_MANIFEST_RECONSTRUCTION_2026-12-08.md",
    "research/evidence/CLAIM_BY_CLAIM_LEDGER_2026-12-08.md",
]
HOLDS = ["LUNA_TAN", "POTETO", "BRD-07", "ERA LOST ARCHIVE"]

def read(rel: str) -> str:
    path = ROOT / rel
    return path.read_text(encoding="utf-8") if path.exists() else ""

def run() -> dict:
    checks = []
    def add(name: str, passed: bool, detail: str) -> None:
        checks.append({"check": name, "passed": bool(passed), "detail": detail})

    missing = [item for item in REQUIRED if not (ROOT / item).is_file()]
    add("required_files", not missing, "missing=" + ",".join(missing))
    combined = "\\n".join(read(item) for item in REQUIRED)
    add("append_only_policy",
        "ADD MORE, NEVER ERASE" in combined or "APPEND_ONLY" in combined,
        "append-only wording remains present")
    missing_holds = [item for item in HOLDS if item not in combined]
    add("strict_hold_invariants", not missing_holds, "missing=" + ",".join(missing_holds))
    add("versionless_tgpsc", "NO_VERSION" in combined, "TGPSC must remain versionless")
    add("simulation_boundary", "SIMULATION_ONLY" in combined, "simulation boundary must remain explicit")

    manifest = read("research/evidence/105_SOURCE_MANIFEST_RECONSTRUCTION_2026-12-08.md")
    add("105_manifest_honesty",
        "not an audited count" in manifest and "SRC-105" in manifest,
        "missing original bibliography must be disclosed; recovery slots retained")

    package = read("package.json")
    entry = read("index.js")
    mismatch = ('"start": "node index.js"' in package and
                ("import sqlite3" in entry or "from datetime import" in entry))
    add("runtime_mismatch_detected", mismatch,
        "Node start script points at Python-syntax index.js" if mismatch
        else "known mismatch not detected; manual inspection required")

    report = {
        "audit": "N001_RETROSPECTIVE_INTEGRITY",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "mode": "READ_ONLY_STATIC_AUDIT",
        "execution_authorized": False,
        "source_records_mutated": False,
        "network_access": False,
        "checks": checks,
        "passed": sum(1 for item in checks if item["passed"]),
        "failed": sum(1 for item in checks if not item["passed"]),
        "overall": "PASS" if all(item["passed"] for item in checks) else "HOLD",
    }
    output = ROOT / "reports/retrospective/retrospective-integrity-audit.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\\n",
                      encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return report

if __name__ == "__main__":
    result = run()
    raise SystemExit(0 if result["overall"] == "PASS" else 1)
