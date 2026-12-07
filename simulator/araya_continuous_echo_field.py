#!/usr/bin/env python3
"""ARAYA Continuous Echo Field: append-only, time-aware software event simulation.

This is a software model, not a biological organism, physical field, or always-on service.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.678713+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations
import argparse, hashlib, json, uuid
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

PROTOCOL = "ARAYA-CONTINUOUS-ECHO-FIELD-A"
NAMESPACE = uuid.UUID("5c8a1a7d-9d4c-4b8a-9f30-6a1b8c2e4d71")
EVIDENCE = {"USER_PROVIDED", "UNVERIFIED", "VERIFIED", "UNKNOWN"}
MAX_HOPS_HARD_LIMIT = 3

def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")

def parse_timestamp(value: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("timestamp_utc is required")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("timestamp_utc must include a timezone")
    return parsed.astimezone(timezone.utc)

def canonical(value: dict) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))

def make_event(*, source_ref: str, node_id: str, event_type: str, summary: str,
               evidence_status: str = "UNVERIFIED", parent_event_ids: Iterable[str] = (),
               echo_of: str | None = None, hop: int = 0, timestamp_utc: str | None = None,
               event_id: str | None = None) -> dict:
    if not all(isinstance(x, str) and x.strip() for x in (source_ref, node_id, event_type, summary)):
        raise ValueError("source_ref, node_id, event_type and summary are required")
    if evidence_status not in EVIDENCE:
        raise ValueError("unsupported evidence_status")
    if not isinstance(hop, int) or hop < 0 or hop > MAX_HOPS_HARD_LIMIT:
        raise ValueError("hop must be between 0 and 3")
    stamp = timestamp_utc or utc_now()
    parse_timestamp(stamp)
    parents = sorted(set(parent_event_ids))
    identity = {"source_ref": source_ref, "node_id": node_id, "event_type": event_type,
                "summary": summary, "evidence_status": evidence_status,
                "parent_event_ids": parents, "echo_of": echo_of, "hop": hop}
    eid = event_id or str(uuid.uuid5(NAMESPACE, canonical(identity)))
    record = {"protocol": PROTOCOL, "event_id": eid, **identity, "timestamp_utc": stamp,
              "execution_authorized": False, "external_transmission": False, "status": "SIMULATED"}
    record["record_hash_sha256"] = hashlib.sha256(canonical(record).encode("utf-8")).hexdigest()
    return record

def validate_event(record: dict) -> None:
    if not isinstance(record, dict) or record.get("protocol") != PROTOCOL:
        raise ValueError("invalid protocol")
    if record.get("execution_authorized") is not False or record.get("external_transmission") is not False:
        raise ValueError("execution and external transmission must remain disabled")
    if record.get("evidence_status") not in EVIDENCE:
        raise ValueError("invalid evidence status")
    parse_timestamp(record.get("timestamp_utc", ""))
    expected = hashlib.sha256(canonical({k:v for k,v in record.items() if k != "record_hash_sha256"}).encode("utf-8")).hexdigest()
    if record.get("record_hash_sha256") != expected:
        raise ValueError("record hash mismatch")

def read_ledger(path: str | Path) -> list[dict]:
    target = Path(path)
    if not target.exists():
        return []
    rows, seen = [], {}
    for line_no, line in enumerate(target.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
            validate_event(row)
        except (json.JSONDecodeError, ValueError) as exc:
            raise ValueError(f"invalid ledger row {line_no}: {exc}") from exc
        eid = row["event_id"]
        if eid in seen and seen[eid] != row:
            raise ValueError(f"conflicting duplicate event_id at line {line_no}")
        if eid not in seen:
            rows.append(row)
            seen[eid] = row
    return rows

def append_event(path: str | Path, record: dict) -> bool:
    """Append immutable event once. Identical IDs are idempotent; conflicts fail closed."""
    validate_event(record)
    rows = read_ledger(path)
    for existing in rows:
        if existing["event_id"] == record["event_id"]:
            if existing == record:
                return False
            raise ValueError("event_id already exists with different content")
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write(canonical(record) + "\n")
    return True

def make_echoes(event: dict, edges: dict[str, list[str]], *, max_hops: int = 1) -> list[dict]:
    """Create bounded local simulated echoes along declared directed edges."""
    validate_event(event)
    if not isinstance(max_hops, int) or not 0 <= max_hops <= MAX_HOPS_HARD_LIMIT:
        raise ValueError("max_hops must be between 0 and 3")
    if max_hops == 0 or event["hop"] >= max_hops:
        return []
    echoes = []
    for peer in sorted(set(edges.get(event["node_id"], []))):
        if peer == event["node_id"]:
            continue
        echoes.append(make_event(
            source_ref=event["source_ref"], node_id=peer, event_type="ECHO_RECEIVED",
            summary="Derived signal reference; original source record remains unchanged.",
            evidence_status=event["evidence_status"], parent_event_ids=[event["event_id"]],
            echo_of=event["event_id"], hop=event["hop"] + 1, timestamp_utc=event["timestamp_utc"]))
    return echoes

def field_snapshot(records: list[dict], edges: dict[str, list[str]]) -> dict:
    for row in records:
        validate_event(row)
    nodes = sorted({r["node_id"] for r in records} | set(edges))
    evidence_counts = Counter(r["evidence_status"] for r in records)
    times = sorted(parse_timestamp(r["timestamp_utc"]) for r in records)
    return {
        "protocol": PROTOCOL, "mode": "SIMULATION_ONLY",
        "event_count": len(records), "node_count": len(nodes), "nodes": nodes,
        "declared_directed_edge_count": sum(len(set(v)) for v in edges.values()),
        "echo_event_count": sum(r["event_type"] == "ECHO_RECEIVED" for r in records),
        "evidence_counts": {k:evidence_counts.get(k,0) for k in sorted(EVIDENCE)},
        "time_start_utc": times[0].isoformat().replace("+00:00","Z") if times else None,
        "time_end_utc": times[-1].isoformat().replace("+00:00","Z") if times else None,
        "data_density": len(records) / max(1,len(nodes)),
        "source_records_mutated": False, "deletions": 0,
        "biological_life_claim": False, "execution_authorized": False,
        "external_transmission": False}

def run_simulation(cycles: int = 3) -> dict:
    if not isinstance(cycles,int) or not 1 <= cycles <= 100:
        raise ValueError("cycles must be between 1 and 100")
    edges = {"ARS-ROOT-01":["ARS-MEM-01","ARS-SYN-01"],
             "ARS-MEM-01":["ARS-GOV-01"], "ARS-GOV-01":["ARS-SYN-01"],
             "ARS-SYN-01":["ARS-AXON-01"], "ARS-AXON-01":["ARS-MITO-01"],
             "ARS-MITO-01":["ARS-ROOT-01"]}
    ledger = []
    for cycle in range(1,cycles+1):
        root = make_event(source_ref="SIMULATION:ARAYA_ECHO_FIELD", node_id="ARS-ROOT-01",
            event_type="INPUT_RECEIVED", summary=f"Simulated input event for cycle {cycle}.",
            evidence_status="UNVERIFIED", timestamp_utc=utc_now())
        ledger.append(root)
        ledger.extend(make_echoes(root,edges,max_hops=1))
    return {"system":"ARAYA_CONTINUOUS_ECHO_FIELD","version":"1.0.0","cycles":cycles,
            "records":ledger,"field":field_snapshot(ledger,edges),
            "governance":{"add_more_never_erase":True,"unknown_source":"HOLD",
            "verify_before_integration":True,"append_only":True,"bounded_echo_hops":1,
            "max_hops_hard_limit":MAX_HOPS_HARD_LIMIT,"external_write_authorized":False}}

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cycles",type=int,default=3)
    parser.add_argument("--output",default="-")
    parser.add_argument("--ledger")
    args = parser.parse_args()
    if not 1 <= args.cycles <= 100:
        parser.error("--cycles must be between 1 and 100")
    result = run_simulation(args.cycles)
    if args.ledger:
        for record in result["records"]:
            append_event(args.ledger,record)
        result["ledger_record_count"] = len(read_ledger(args.ledger))
    payload = json.dumps(result,ensure_ascii=False,indent=2) + "\n"
    if args.output == "-":
        print(payload,end="")
    else:
        target = Path(args.output)
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(payload,encoding="utf-8")

if __name__ == "__main__":
    main()
