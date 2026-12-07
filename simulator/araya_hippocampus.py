"""ARAYA HIPPOCAMPUS: append-only memory ledger and retrieval index.

Software simulation only. It is not a biological hippocampus, autonomous agent,
or authorization system. Original records are never overwritten or deleted.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.684462+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations
import argparse
import hashlib
import json
import re
import uuid
from datetime import datetime, timezone
from pathlib import Path

PROTOCOL = "ARAYA-HIPPOCAMPUS-A"
NAMESPACE = uuid.UUID("6a1f8a42-c56d-4d2a-b71e-6a9b0f6e8a21")
ALLOWED_EVIDENCE = {"USER_PROVIDED", "UNVERIFIED", "VERIFIED", "UNKNOWN"}
STOP = {"the", "and", "or", "a", "an", "to", "of", "in", "on", "for", "is", "are"}

def _tokens(value: str) -> set[str]:
    return {x for x in re.findall(r"[\w-]+", value.casefold()) if len(x) > 1 and x not in STOP}

def make_memory(content: str, source_ref: str, tags=None, evidence_status="USER_PROVIDED",
                created_at: datetime | None = None, memory_id: str | None = None) -> dict:
    if not content or not content.strip():
        raise ValueError("content must not be empty")
    if not source_ref or not source_ref.strip():
        raise ValueError("source_ref is required")
    if evidence_status not in ALLOWED_EVIDENCE:
        raise ValueError("unsupported evidence_status")
    stamp = created_at or datetime.now(timezone.utc)
    if stamp.tzinfo is None:
        raise ValueError("created_at must be timezone-aware")
    canonical = json.dumps({"source_ref": source_ref, "content": content, "tags": sorted(set(tags or []))},
                           ensure_ascii=False, sort_keys=True)
    mid = memory_id or str(uuid.uuid5(NAMESPACE, canonical))
    return {
        "protocol": PROTOCOL,
        "memory_id": mid,
        "content_hash": hashlib.sha256(content.encode("utf-8")).hexdigest(),
        "source_ref": source_ref,
        "content": content,
        "tags": sorted(set(tags or [])),
        "tokens": sorted(_tokens(content + " " + " ".join(tags or []))),
        "evidence_status": evidence_status,
        "created_at": stamp.astimezone(timezone.utc).isoformat(),
        "status": "stored_simulation",
        "supersedes": None,
        "execution_authorized": False,
    }

def append_memory(path: str | Path, record: dict) -> bool:
    """Append once by memory_id. Existing ledger rows are immutable."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    existing = list_memories(target)
    if any(x["memory_id"] == record["memory_id"] for x in existing):
        return False
    with target.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
    return True

def list_memories(path: str | Path) -> list[dict]:
    target = Path(path)
    if not target.exists():
        return []
    rows = []
    with target.open("r", encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"invalid ledger JSON at line {line_no}") from exc
            if row.get("protocol") != PROTOCOL or row.get("execution_authorized") is not False:
                raise ValueError(f"invalid or unsafe record at line {line_no}")
            rows.append(row)
    return rows

def retrieve(path: str | Path, query: str, limit=20) -> list[dict]:
    wanted = _tokens(query)
    if not wanted:
        return []
    scored = []
    for row in list_memories(path):
        haystack = set(row.get("tokens", [])) | _tokens(row.get("content", "")) | set(row.get("tags", []))
        score = len(wanted & haystack)
        if score:
            scored.append((score, row))
    scored.sort(key=lambda pair: (-pair[0], pair[1]["created_at"], pair[1]["memory_id"]))
    return [row for _, row in scored[:max(0, limit)]]

def consolidate(path: str | Path) -> dict:
    """Create a derived index; never combine, edit, or delete source memories."""
    rows = list_memories(path)
    by_tag = {}
    by_source = {}
    for row in rows:
        by_source.setdefault(row["source_ref"], []).append(row["memory_id"])
        for tag in row.get("tags", []):
            by_tag.setdefault(tag, []).append(row["memory_id"])
    return {
        "protocol": PROTOCOL,
        "memory_count": len(rows),
        "source_count": len(by_source),
        "tag_index": {k: sorted(v) for k, v in sorted(by_tag.items())},
        "source_index": {k: sorted(v) for k, v in sorted(by_source.items())},
        "evidence_counts": {k: sum(r["evidence_status"] == k for r in rows)
                            for k in sorted(ALLOWED_EVIDENCE)},
        "source_records_mutated": False,
        "deletions": 0,
        "execution_authorized": False,
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", default="reports/hippocampus/memory-ledger.jsonl")
    parser.add_argument("--demo", action="store_true", help="append a clearly labelled sample memory")
    parser.add_argument("--query", default="")
    parser.add_argument("--index", action="store_true")
    args = parser.parse_args()
    if args.demo:
        sample = make_memory("Sample memory: DENDRITE receives, SYNAPSE checks, AXON forwards.",
                             "SIMULATION:DEMO", ["araya", "neural-junction"], "UNVERIFIED")
        append_memory(args.ledger, sample)
    if args.query:
        print(json.dumps(retrieve(args.ledger, args.query), ensure_ascii=False, indent=2))
    if args.index:
        print(json.dumps(consolidate(args.ledger), ensure_ascii=False, indent=2))
    if not args.query and not args.index and not args.demo:
        parser.print_help()

if __name__ == "__main__":
    main()
