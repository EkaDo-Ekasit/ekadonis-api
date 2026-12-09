#!/usr/bin/env python3
"""Offline structural checks for the NOAH biblical synthesis package."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
research = ROOT / "research"
rooms = ROOT / "rooms"
record = json.loads((research / "NOAH_BIBLICAL_SYNTHESIS_NO_VERSION.json").read_text(encoding="utf-8"))
routing = json.loads((rooms / "NOAH_CROSS_ROOM_ROUTING_NO_VERSION.json").read_text(encoding="utf-8"))
report = (research / "NOAH_BIBLICAL_SYNTHESIS_NO_VERSION.md").read_text(encoding="utf-8")

assert record["version"] == "NO_VERSION"
assert record["operational_mode"] == "SIMULATION_ONLY"
assert record["invariant"] == "COMPOSITE_PRESERVATION_WITHOUT_SOURCE_CONTENT_FUSION"
assert {"tebah", "zakar", "berit"} <= {x["term"] for x in record["sources"]["lexical"]}
assert len(record["room_maps"]["noah_M01_M06"]) == 6
assert len(record["room_maps"]["human_cell_time_organ_atlas"]) == 6
assert len(routing["noah_rooms"]) == 6
assert len(routing["human_cell_time_organ_atlas_rooms"]) == 6
assert routing["automatic_fanout"] is False
assert routing["routing_policy"]["route_is_intent_not_permission"] is True
assert routing["routing_policy"]["per_capsule_authorization_required"] is True
assert routing["routing_policy"]["bundle_permissions_inherited"] is False
assert next(x for x in routing["noah_rooms"] if x["id"] == "M04")["status"] == "HOLD"
assert "no_live_transfer" in record["nonclaims"]
assert "no_account_wide_fanout" in record["nonclaims"]
assert "HOLD_WITHOUT_DESTROYING" in record["invariants"]
for term in ("Genesis 6-9", "Genesis 8:1", "Genesis 9:8-17", "tebah", "zakar", "berit"):
    assert term in report
print("NOAH biblical synthesis structural validation: PASS")
