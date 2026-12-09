#!/usr/bin/env python3
"""RAK KAEW TIME-TRACE: offline, append-only time provenance and verification.

This tool records source-supplied time claims. It does not crawl the web,
contact the Foundation, authenticate publishers, or prove that an event occurred.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import uuid
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

CAPSULE_ID = "RAK-KAEW-TIME-TRACE"
ZERO_HASH = "0" * 64
EVIDENCE = {"UNVERIFIED", "SOURCE_OBSERVED", "CORROBORATED", "CONFLICT", "RETRACTED"}
PERMISSIONS = {"HOLD", "APPROVED", "REJECTED"}
TIME_RE = re.compile(r"^(?:[01]\d|2[0-3]):[0-5]\d$")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="microseconds").replace("+00:00", "Z")


def canonical_bytes(record: dict[str, Any]) -> bytes:
    body = {k: v for k, v in record.items() if k != "record_hash"}
    return json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def digest(record: dict[str, Any]) -> str:
    return hashlib.sha256(canonical_bytes(record)).hexdigest()


def parse_source_time(value: str | None) -> tuple[str | None, str, str | None]:
    """Return original, precision, normalized UTC. Date-only has no invented time."""
    if value is None:
        return None, "UNKNOWN", None
    raw = value.strip()
    if not raw:
        raise ValueError("source_time must be non-empty when supplied")
    try:
        d = date.fromisoformat(raw)
        return raw, "DATE", None
    except ValueError:
        pass
    normalized_input = raw[:-1] + "+00:00" if raw.endswith("Z") else raw
    try:
        dt = datetime.fromisoformat(normalized_input)
    except ValueError as exc:
        raise ValueError("source_time must be ISO-8601 date or datetime") from exc
    if dt.tzinfo is None or dt.utcoffset() is None:
        raise ValueError("datetime source_time must include an explicit UTC offset")
    return raw, "DATETIME", dt.astimezone(timezone.utc).isoformat(timespec="microseconds").replace("+00:00", "Z")


def normalize_zone(name: str) -> str:
    try:
        ZoneInfo(name)
    except ZoneInfoNotFoundError as exc:
        raise ValueError(f"unknown IANA timezone: {name}") from exc
    return name


def time_number_minutes(value: str) -> int:
    if not TIME_RE.fullmatch(value):
        raise ValueError("time_number must use HH:MM (00:00–23:59)")
    hour, minute = map(int, value.split(":"))
    return hour * 60 + minute


def format_time_number(minutes: int) -> str:
    minutes %= 1440
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def simulate_rotations(value: str) -> dict[str, Any]:
    """Toy circular time-of-day offsets; not a clock correction or source fact."""
    original = time_number_minutes(value)
    result: dict[str, Any] = {"mode": "SIMULATION_ONLY", "original": value, "unit": "minutes_since_midnight"}
    for label, offset in (("rotate_90_plus_6h", 360), ("rotate_180_plus_12h", 720)):
        shifted = (original + offset) % 1440
        restored = (shifted - offset) % 1440
        result[label] = format_time_number(shifted)
        result[label + "_reverse"] = format_time_number(restored)
        result[label + "_round_trip_pass"] = restored == original
    result["interpretation"] = "Arithmetic round-trip only; does not verify an event timestamp."
    return result


def read_ledger(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    rows: list[dict[str, Any]] = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid JSON on line {line_no}: {exc}") from exc
    return rows


def verify_records(records: list[dict[str, Any]]) -> tuple[bool, str]:
    previous = ZERO_HASH
    for sequence, record in enumerate(records, 1):
        if record.get("capsule_id") != CAPSULE_ID:
            return False, f"record {sequence}: capsule_id mismatch"
        if record.get("sequence") != sequence:
            return False, f"record {sequence}: sequence mismatch"
        if record.get("evidence_status") not in EVIDENCE:
            return False, f"record {sequence}: invalid evidence_status"
        if record.get("permission") not in PERMISSIONS:
            return False, f"record {sequence}: invalid permission"
        if record.get("previous_hash") != previous:
            return False, f"record {sequence}: previous_hash mismatch"
        try:
            parse_source_time(record.get("source_time"))
            normalize_zone(record["display_timezone"])
            if record.get("time_number") is not None:
                rotation = simulate_rotations(record["time_number"])
                if not all(rotation[k] for k in (
                    "rotate_90_plus_6h_round_trip_pass",
                    "rotate_180_plus_12h_round_trip_pass",
                )):
                    return False, f"record {sequence}: time-number round-trip failed"
        except (ValueError, KeyError) as exc:
            return False, f"record {sequence}: {exc}"
        actual = digest(record)
        if record.get("record_hash") != actual:
            return False, f"record {sequence}: record_hash mismatch"
        previous = actual
    return True, f"verified {len(records)} record(s)"


def create_record(records: list[dict[str, Any]], *, source_url: str, source_title: str,
                  event_title: str, source_time: str | None, display_timezone: str,
                  evidence_status: str, permission: str, time_number: str | None,
                  note: str = "", snapshot_text: str | None = None) -> dict[str, Any]:
    if evidence_status not in EVIDENCE:
        raise ValueError(f"evidence_status must be one of {sorted(EVIDENCE)}")
    if permission not in PERMISSIONS:
        raise ValueError(f"permission must be one of {sorted(PERMISSIONS)}")
    if not source_url.startswith(("https://", "http://")):
        raise ValueError("source_url must be an explicit http(s) URL")
    if not source_title.strip() or not event_title.strip():
        raise ValueError("source_title and event_title must be non-empty")
    ok, detail = verify_records(records)
    if not ok:
        raise ValueError(f"refusing append: existing ledger failed verification: {detail}")
    original, precision, utc_value = parse_source_time(source_time)
    zone = normalize_zone(display_timezone)
    rotation = simulate_rotations(time_number) if time_number else None
    record: dict[str, Any] = {
        "capsule_id": CAPSULE_ID,
        "record_id": str(uuid.uuid4()),
        "sequence": len(records) + 1,
        "source_url": source_url,
        "source_title": source_title[:300],
        "event_title": event_title[:500],
        "source_time": original,
        "source_time_precision": precision,
        "source_time_utc": utc_value,
        "display_timezone": zone,
        "observed_at_utc": utc_now(),
        "recorded_at_utc": utc_now(),
        "evidence_status": evidence_status,
        "permission": permission,
        "action_mode": "READ_ONLY_NO_EXTERNAL_WRITE",
        "time_number": time_number,
        "time_number_simulation": rotation,
        "snapshot_sha256": hashlib.sha256(snapshot_text.encode("utf-8")).hexdigest() if snapshot_text is not None else None,
        "note": note[:2000],
        "previous_hash": records[-1]["record_hash"] if records else ZERO_HASH,
    }
    record["record_hash"] = digest(record)
    return record


def append_record(path: Path, record: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(record, sort_keys=True, ensure_ascii=False) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("record", help="append one source-time record; default is HOLD")
    add.add_argument("--ledger", required=True)
    add.add_argument("--source-url", required=True)
    add.add_argument("--source-title", required=True)
    add.add_argument("--event-title", required=True)
    add.add_argument("--source-time")
    add.add_argument("--timezone", default="Asia/Bangkok")
    add.add_argument("--evidence-status", choices=sorted(EVIDENCE), default="UNVERIFIED")
    add.add_argument("--permission", choices=sorted(PERMISSIONS), default="HOLD")
    add.add_argument("--time-number", help="optional HH:MM for SIMULATION_ONLY rotation")
    add.add_argument("--note", default="")
    verify = sub.add_parser("verify", help="verify append-only sequence and SHA-256 chain")
    verify.add_argument("--ledger", required=True)
    rotate = sub.add_parser("simulate", help="simulate reversible time-number offsets")
    rotate.add_argument("--time-number", required=True)
    args = parser.parse_args()

    if args.command == "simulate":
        print(json.dumps(simulate_rotations(args.time_number), ensure_ascii=False, indent=2))
        return 0

    path = Path(args.ledger)
    if args.command == "verify":
        ok, detail = verify_records(read_ledger(path))
        print(("PASS: " if ok else "HOLD: ") + detail)
        return 0 if ok else 2

    records = read_ledger(path)
    record = create_record(
        records, source_url=args.source_url, source_title=args.source_title,
        event_title=args.event_title, source_time=args.source_time,
        display_timezone=args.timezone, evidence_status=args.evidence_status,
        permission=args.permission, time_number=args.time_number, note=args.note,
    )
    append_record(path, record)
    print(json.dumps({
        "record_id": record["record_id"], "sequence": record["sequence"],
        "record_hash": record["record_hash"], "evidence_status": record["evidence_status"],
        "permission": record["permission"],
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
