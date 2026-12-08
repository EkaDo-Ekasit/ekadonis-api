#!/usr/bin/env python3
"""Offline, metadata-only validator for NEBULA BTC HAGFISH.

No network access, wallet access, transaction creation, or external writes.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "research" / "btc"

FORBIDDEN_KEYS = {
    "private_key", "seed_phrase", "mnemonic", "wallet_secret",
    "api_secret", "access_token", "password", "signing_key",
}
REQUIRED_ROOMS = {"M01", "M02", "M03", "M04", "M05", "M06"}


def load(name: str):
    with (BASE / name).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def walk_keys(value):
    if isinstance(value, dict):
        for key, child in value.items():
            yield str(key).lower()
            yield from walk_keys(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk_keys(child)


def validate() -> list[str]:
    errors: list[str] = []
    manifest = load("NEBULA_BTC_HAGFISH_001.json")
    fixtures = load("BTC_SYNTHETIC_TEST_FIXTURES.json")
    routing = load("NEBULA_BTC_ROOM_ROUTING.json")
    snapshot = load("BTC_MARKET_OBSERVATION_2026-12-09.json")

    if manifest.get("mode") != "SIMULATION_ONLY":
        errors.append("manifest must remain SIMULATION_ONLY")
    if manifest.get("status") != "REFERENCE_ONLY":
        errors.append("manifest status must be REFERENCE_ONLY")
    if manifest.get("version") != "NO_VERSION":
        errors.append("version policy must remain NO_VERSION")
    if manifest.get("external_writes") is not False:
        errors.append("external_writes must be false")
    if manifest.get("runtime_activation") is not False:
        errors.append("runtime_activation must be false")

    room_ids = {room.get("room_id") for room in routing.get("project_rooms", [])}
    if room_ids != REQUIRED_ROOMS:
        errors.append("routing must contain exactly M01-M06")

    if fixtures.get("synthetic") is not True or fixtures.get("not_measurements") is not True:
        errors.append("fixtures must be explicitly synthetic and not measurements")

    if snapshot.get("evidence_state") != "EXCHANGE_OBSERVED":
        errors.append("market snapshot must retain EXCHANGE_OBSERVED state")
    if snapshot.get("symbol") != "BTCUSDT" or snapshot.get("quote_asset") != "USDT":
        errors.append("market snapshot must retain venue pair and quote asset")
    if snapshot.get("trade_or_order_placed") is not False:
        errors.append("market observation must confirm no trade/order was placed")

    for name in (
        "NEBULA_BTC_HAGFISH_001.json",
        "BTC_PUBLIC_SOURCE_REGISTER.json",
        "BTC_SYNTHETIC_TEST_FIXTURES.json",
        "NEBULA_BTC_ROOM_ROUTING.json",
        "BTC_MARKET_OBSERVATION_2026-12-09.json",
    ):
        forbidden = FORBIDDEN_KEYS.intersection(walk_keys(load(name)))
        if forbidden:
            errors.append(f"{name} contains forbidden secret-like keys: {sorted(forbidden)}")

    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        raise SystemExit("\n".join(problems))
    print("BTC HAGFISH metadata validation: PASS")
