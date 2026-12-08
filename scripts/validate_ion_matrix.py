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

    # Additive lanthanide 59-66 chemical/materials subgraph; keep the four
    # physiological nutrient axes above unchanged.
    extension = data.get("lanthanide_extension", {})
    require(extension.get("record_id") == "N001-LANTHANIDE-59-66-001", "lanthanide extension identity missing")
    profile_path = root / extension.get("repository_path", "")
    require(profile_path.is_file(), "lanthanide profile reference file missing")
    profile_data = json.loads(profile_path.read_text(encoding="utf-8"))
    lanthanides = profile_data.get("elements", [])
    expected_lanthanides = {59: "Pr", 60: "Nd", 61: "Pm", 62: "Sm", 63: "Eu", 64: "Gd", 65: "Tb", 66: "Dy"}
    require(len(lanthanides) == 8, "expected exactly eight lanthanide records (Z=59-66)")
    lanthanide_ids = [item.get("id") for item in lanthanides]
    lanthanide_z = [item.get("atomic_number") for item in lanthanides]
    require(len(set(lanthanide_ids)) == 8, "duplicate lanthanide node id")
    require(set(lanthanide_z) == set(expected_lanthanides), "lanthanide atomic-number range mismatch")
    for item in lanthanides:
        z = item["atomic_number"]
        require(item.get("symbol") == expected_lanthanides[z], f"Z={z}: symbol mismatch")
        require(item.get("biological_role") == "NO_KNOWN_ESSENTIAL_BIOLOGICAL_ROLE", f"{item['symbol']}: unsupported biological role")
        require(item.get("human_trace_nutrient_status") == "NOT_ESTABLISHED_AS_ESSENTIAL_HUMAN_NUTRIENT", f"{item['symbol']}: nutrient firewall missing")
        require(item.get("common_oxidation_states"), f"{item['symbol']}: oxidation-state field missing")
        require(bool(item.get("repository_path")), f"{item['symbol']}: repository path missing")
        require(item.get("source_ids") and set(item["source_ids"]) <= source_id_set, f"{item['symbol']}: unresolved source ids")
        require(bool(item.get("safety_boundary")), f"{item['symbol']}: safety boundary missing")
        if z == 61:
            require(item.get("repository_path") == "research/elements/promethium/PROMETHIUM_REFERENCE.json", "Pm must reuse existing canonical reference path")
            require(item.get("source_artifact_pr") == 41 and item.get("source_branch") == "n001-promethium-pm61-reference-20261209", "Pm existing PR #41 lineage missing")
            require(item.get("standard_atomic_weight") is None, "Pm must not be assigned a standard atomic weight")
            require("no stable isotope" in item.get("isotope_summary", "").lower(), "Pm radioactive isotope boundary missing")
        else:
            require(item.get("repository_path", "").startswith("research/elements/lanthanides/"), f"{item['symbol']}: repository path missing")
            element_file = root / item["repository_path"]
            require(element_file.is_file(), f"{item['symbol']}: element reference file missing")
            element_data = json.loads(element_file.read_text(encoding="utf-8"))
            require(element_data.get("record_id") == item.get("record_id"), f"{item['symbol']}: element file record mismatch")
            require(element_data.get("element", {}).get("atomic_number") == z, f"{item['symbol']}: element file atomic number mismatch")
    require(set(extension.get("elements", [])[i].get("id") for i in range(8)) == set(lanthanide_ids), "matrix/profile lanthanide node mismatch")
    checks.append("lanthanide 59-66 identities, source links and biological firewall")
    routes = extension.get("room_routes", [])
    require({item.get("room") for item in routes} == {"M01", "M02", "M03", "M04", "M05", "M06"}, "lanthanide room route set must cover M01-M06")
    require(extension.get("room_route_policy") == "CONCEPTUAL_METADATA_ONLY_NO_AUTOMATIC_FANOUT", "lanthanide room route must remain metadata-only")
    require(all(item.get("route") and item.get("allowed") for item in routes), "lanthanide room route metadata incomplete")
    checks.append("conceptual M01-M06 room routing and no-fanout policy")

    material_edges = data.get("lanthanide_material_edges", [])
    require(len(material_edges) >= 6, "lanthanide material cross-links missing")
    allowed_edge_status = {"MATERIALS_CONTEXT_ONLY", "STRUCTURAL_COMPARISON_ONLY"}
    allowed_endpoints = set(lanthanide_ids) | set(EXPECTED_NODES)
    for index, edge in enumerate(material_edges):
        require(edge.get("from") in allowed_endpoints and edge.get("to") in allowed_endpoints, f"lanthanide edge {index}: unknown endpoint")
        require(edge.get("from") != edge.get("to"), f"lanthanide edge {index}: self-link")
        require(edge.get("evidence_status") in allowed_edge_status, f"lanthanide edge {index}: invalid evidence class")
        require(edge.get("source_ids") and set(edge["source_ids"]) <= source_id_set, f"lanthanide edge {index}: unresolved source")
        require(bool(edge.get("hold_boundary", "").strip()), f"lanthanide edge {index}: HOLD boundary missing")
    checks.append("lanthanide typed material links and HOLD boundaries")

    fixture_path = root / data.get("synthetic_fixture", {}).get("path", "")
    require(fixture_path.is_file(), "lanthanide synthetic fixture file missing")
    fixture_data = json.loads(fixture_path.read_text(encoding="utf-8"))
    require(fixture_data.get("data_class") == "SYNTHETIC", "fixture data_class must be SYNTHETIC")
    require(fixture_data.get("real_world_observation") is False, "fixture must not be represented as real-world observation")
    require(fixture_data.get("not_for_scientific_inference") is True, "fixture scientific-inference firewall missing")
    fixture_rows = fixture_data.get("fixtures", [])
    require(len(fixture_rows) == 8, "expected eight synthetic fixture rows")
    require({row.get("atomic_number") for row in fixture_rows} == set(expected_lanthanides), "synthetic fixture element coverage mismatch")
    require(all(row.get("data_class") == "SYNTHETIC" and row.get("real_world_observation") is False and row.get("not_for_scientific_inference") is True for row in fixture_rows), "synthetic fixture row firewall mismatch")
    checks.append("synthetic fixture separation and element coverage")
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
