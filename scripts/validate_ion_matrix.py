#!/usr/bin/env python3
"""Validate the N001 Ion & Trace Element Matrix using only Python stdlib."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MATRIX = ROOT / "research/ion-matrix/ION_TRACE_MATRIX.json"
EXPECTED_NODES = {
    "MN": "N001-MN-REF-001",
    "FE2": "N001-FE2-REF-001",
    "ZN2": "N001-ZN2-REF-001",
    "CA2": "N001-CA2-REF-001",
}
EXPECTED_SOURCE_PATHS = {
    "N001-MN-REF-001": "research/elements/manganese/MANGANESE_REFERENCE.json",
    "N001-FE2-REF-001": "research/ions/iron/FE2_FERROUS_IRON_REFERENCE.json",
    "N001-ZN2-REF-001": "research/ions/zinc/ZINC_ION_ZN2_REFERENCE.json",
    "N001-CA2-REF-001": "research/ions/calcium/CA2_CALCIUM_ION_REFERENCE.json",
}
REQUIRED_GOVERNANCE = {
    "ADD_MORE_NEVER_ERASE",
    "VERIFY_BEFORE_INTEGRATION",
    "USER_PROVIDED_NOT_EQUAL_VERIFIED",
    "UNKNOWN_SOURCE_HOLD",
}
REQUIRED_EDGE_FIELDS = {"from", "to", "topic", "relationship", "evidence_status", "source_ids", "hold_boundary"}


class ValidationError(Exception):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def validate(data: dict[str, Any], root: Path = ROOT, require_source_files: bool = False) -> list[str]:
    checks: list[str] = []
    require(data.get("schema") == "N001_ION_TRACE_ELEMENT_MATRIX", "unexpected schema")
    require(data.get("record_id") == "N001-ION-MATRIX-001", "unexpected record_id")
    require(data.get("status") == "REFERENCE_ONLY", "matrix must remain REFERENCE_ONLY")
    require(data.get("mode") == "SIMULATION_ONLY", "matrix must remain SIMULATION_ONLY")
    require(data.get("version") == "NO_VERSION", "version must remain NO_VERSION")
    governance = set(data.get("governance", []))
    require(REQUIRED_GOVERNANCE <= governance, "required governance rules missing")
    checks.append("identity/governance")

    nodes = data.get("element_nodes")
    require(isinstance(nodes, list) and len(nodes) == 4, "expected exactly four element nodes")
    node_ids = [n.get("id") for n in nodes]
    require(len(set(node_ids)) == len(node_ids), "duplicate element node id")
    by_id = {n.get("id"): n for n in nodes}
    require(set(by_id) == set(EXPECTED_NODES), "element node set mismatch")
    for node_id, record_id in EXPECTED_NODES.items():
        node = by_id[node_id]
        require(node.get("record_id") == record_id, f"{node_id}: record_id mismatch")
        require(node.get("repository_path") == EXPECTED_SOURCE_PATHS[record_id], f"{node_id}: source path mismatch")
        require(isinstance(node.get("species"), list) and node["species"], f"{node_id}: species missing")
        require(isinstance(node.get("pull_request"), int), f"{node_id}: PR reference missing")
    checks.append("four source-node identities and paths")

    sources = data.get("source_register")
    require(isinstance(sources, list) and sources, "source_register missing")
    source_ids = [s.get("id") for s in sources]
    require(len(source_ids) == len(set(source_ids)), "duplicate source id")
    for source in sources:
        if source.get("status") == "UNKNOWN_SOURCE_HOLD":
            require(not source.get("url"), "HOLD source must not contain an invented URL")
            require(bool(source.get("hold_boundary")), "HOLD source boundary missing")
        else:
            require(source.get("url", "").startswith("https://"), "verified source URL must use HTTPS")
    source_id_set = set(source_ids)
    checks.append("source register uniqueness and URLs")

    edges = data.get("crosslink_edges")
    require(isinstance(edges, list) and len(edges) >= 7, "expected at least seven cross-link edges")
    for index, edge in enumerate(edges):
        require(REQUIRED_EDGE_FIELDS <= set(edge), f"edge {index}: required field missing")
        require(edge["from"] in by_id and edge["to"] in by_id, f"edge {index}: unknown endpoint")
        require(edge["from"] != edge["to"], f"edge {index}: self-link is not allowed")
        require(edge["evidence_status"] not in ("VERIFIED", "PROVEN"), f"edge {index}: unsupported certainty label")
        require(edge["source_ids"] and set(edge["source_ids"]) <= source_id_set, f"edge {index}: unresolved source id")
        require(isinstance(edge["hold_boundary"], str) and edge["hold_boundary"].strip(), f"edge {index}: HOLD boundary missing")
    checks.append("cross-link endpoints, evidence and HOLD boundaries")

    cofactors = data.get("enzyme_cofactor_matrix")
    require(isinstance(cofactors, list) and cofactors, "enzyme_cofactor_matrix missing")
    by_enzyme = {item.get("enzyme"): item for item in cofactors}
    mnsod = by_enzyme.get("MnSOD / SOD2")
    require(mnsod is not None and mnsod.get("metal") == "Mn", "MnSOD/SOD2 must specify Mn")
    require("Fe" in mnsod.get("critical_caveat", ""), "MnSOD iron mis-metallation caveat missing")
    cuzn = by_enzyme.get("Cu/Zn-SOD / SOD1")
    require(cuzn is not None and "Cu" in cuzn.get("metal", "") and "Zn" in cuzn.get("metal", ""),
            "SOD1 must identify both Cu and Zn")
    require("Cu catalytic" in cuzn.get("function", "") and "Zn structural" in cuzn.get("function", ""), "SOD1 catalytic/structural distinction missing")
    require("Fe-SOD" in by_enzyme, "distinct Fe-SOD family entry missing")
    checks.append("enzyme cofactor specificity (MnSOD, Fe-SOD, Cu/Zn-SOD)")

    redox = data.get("mitochondrial_redox_model", {})
    require("Mn2+/Mn3+" in redox.get("step_1", ""), "MnSOD redox cycle missing")
    require("H2O2" in redox.get("step_2", ""), "downstream peroxide handling missing")
    require("Fenton" in redox.get("iron_boundary", ""), "iron/Fenton context boundary missing")
    require("not" in redox.get("zinc_boundary", "").lower(), "zinc redox boundary missing")
    require("not" in redox.get("calcium_boundary", "").lower(), "calcium catalytic-metal boundary missing")
    checks.append("mitochondrial redox boundaries")

    homeostasis = data.get("mineral_homeostasis_model", {})
    for axis in ("calcium_axis", "iron_axis", "zinc_axis", "manganese_axis"):
        require(isinstance(homeostasis.get(axis), list) and homeostasis[axis], f"{axis} missing")
    checks.append("four distinct homeostasis axes")

    targets = data.get("crosslink_targets", [])
    rooms = {item.get("room") for item in targets}
    require({"M01", "M02", "M03", "M04", "M05", "M06"} <= rooms, "one or more N001 room targets missing")
    rules = data.get("validation_rules", [])
    require(any("Synthetic test fixtures" in rule for rule in rules), "synthetic/measured data separation rule missing")
    require(any("total element concentration" in rule for rule in rules), "species/concentration distinction rule missing")
    checks.append("M01-M06 targets and evidence guardrails")

    artifacts = data.get("source_artifacts", [])
    artifact_ids = {a.get("record_id") for a in artifacts}
    require(artifact_ids == set(EXPECTED_NODES.values()), "source_artifact records mismatch")
    for artifact in artifacts:
        require(artifact.get("path") == EXPECTED_SOURCE_PATHS[artifact["record_id"]], "source artifact path mismatch")
        if require_source_files:
            require((root / artifact["path"]).is_file(), f"source artifact absent: {artifact['path']}")
    checks.append("source artifact lineage" + (" and file presence" if require_source_files else " metadata"))

    safety = data.get("safety_exclusions", [])
    require(safety and "NO_CLINICAL_DIAGNOSIS" in safety, "clinical diagnosis exclusion missing")
    require("NO_SUPPLEMENT_DOSING" in safety, "supplement dosing exclusion missing")
    checks.append("safety exclusions")
    return checks


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--matrix", type=Path, default=DEFAULT_MATRIX)
    parser.add_argument("--require-source-files", action="store_true",
                        help="also require all four source JSON files in this checkout")
    args = parser.parse_args()
    try:
        data = json.loads(args.matrix.read_text(encoding="utf-8"))
        checks = validate(data, root=ROOT, require_source_files=args.require_source_files)
    except (OSError, json.JSONDecodeError, ValidationError, TypeError, KeyError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print(f"PASS: {len(checks)} validation groups")
    for check in checks:
        print(f"  - {check}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
