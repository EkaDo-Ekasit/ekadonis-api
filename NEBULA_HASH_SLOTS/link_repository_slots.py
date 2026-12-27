#!/usr/bin/env python3
"""NEBULA cross-repository Hash Slot linkage (append-only).

Input inventory JSON:
{
  "schema": "NEBULA_REPOSITORY_SLOT_INVENTORY_V1",
  "repositories": [
    {"repository": "owner/repo", "slots": [
      {"slot_id": "sha256-slot:<64 lowercase hex>", "sha256": "<64 lowercase hex>"}
    ]}
  ]
}

This links every slot from one repository to every slot in every other
repository. Original slot digests are never changed or combined in-place.
Pair keys are new derived identities; the loop key commits to the complete
sorted cross-repository pair set for this inventory snapshot.

Run:
  python NEBULA_HASH_SLOTS/link_repository_slots.py --inventory repository_slots.json
  python NEBULA_HASH_SLOTS/link_repository_slots.py --inventory repository_slots.json --dry-run

The inventory must be assembled from the actual Hash Slots manifests of all
repositories. This script does not fetch GitHub data or claim unprovided
repositories are covered. Pair generation is bounded and fails closed before
writing if the configured maximum would be exceeded.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys

INVENTORY_SCHEMA = "NEBULA_REPOSITORY_SLOT_INVENTORY_V1"
PAIR_DOMAIN = b"NEBULA_CROSS_REPOSITORY_SLOT_PAIR_V1\x00"
LOOP_DOMAIN = b"NEBULA_CROSS_REPOSITORY_SLOT_LOOP_V1\x00"
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def read_inventory(path):
    raw = Path(path).read_bytes()
    doc = json.loads(raw)
    if doc.get("schema") != INVENTORY_SCHEMA or not isinstance(doc.get("repositories"), list):
        raise ValueError("FAIL_CLOSED: unsupported inventory schema")
    repos = {}
    for item in doc["repositories"]:
        name = item.get("repository")
        slots = item.get("slots")
        if not isinstance(name, str) or not name.strip() or "/" not in name:
            raise ValueError("FAIL_CLOSED: invalid repository identity")
        if name in repos or not isinstance(slots, list):
            raise ValueError("FAIL_CLOSED: duplicate repository or invalid slots list")
        unique = {}
        for slot in slots:
            digest = slot.get("sha256", "")
            slot_id = slot.get("slot_id", "")
            if not isinstance(digest, str) or not HEX64.fullmatch(digest):
                raise ValueError(f"FAIL_CLOSED: invalid slot digest in {name}")
            if slot_id != "sha256-slot:" + digest:
                raise ValueError(f"FAIL_CLOSED: slot ID mismatch in {name}")
            if digest in unique:
                raise ValueError(f"FAIL_CLOSED: duplicate digest in manifest inventory for {name}")
            unique[digest] = {"slot_id": slot_id, "sha256": digest}
        repos[name] = sorted(unique.values(), key=lambda x: x["sha256"])
    if len(repos) < 2:
        raise ValueError("FAIL_CLOSED: at least two repositories are required")
    normalized = {
        "schema": INVENTORY_SCHEMA,
        "repositories": [
            {"repository": name, "slots": repos[name]}
            for name in sorted(repos)
        ],
    }
    return normalized, sha256(canonical(normalized))


def pair_identity(left_repo, left_digest, right_repo, right_digest):
    left = (left_repo, left_digest)
    right = (right_repo, right_digest)
    if right < left:
        left, right = right, left
    return {
        "left_repository": left[0],
        "left_sha256": left[1],
        "right_repository": right[0],
        "right_sha256": right[1],
    }


def derive_pair(identity):
    return sha256(PAIR_DOMAIN + canonical(identity))


def verify_pair_ledger(path):
    known = {}
    if not path.exists():
        return known
    with path.open("r", encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                raise ValueError(f"FAIL_CLOSED: blank pair ledger line {line_no}")
            row = json.loads(line)
            identity = {k: row.get(k) for k in (
                "left_repository", "left_sha256", "right_repository", "right_sha256"
            )}
            if identity["left_repository"] == identity["right_repository"]:
                raise ValueError(f"FAIL_CLOSED: same-repository pair at line {line_no}")
            if not HEX64.fullmatch(str(identity["left_sha256"])) or not HEX64.fullmatch(str(identity["right_sha256"])):
                raise ValueError(f"FAIL_CLOSED: malformed pair source at line {line_no}")
            if (identity["left_repository"], identity["left_sha256"]) >= (identity["right_repository"], identity["right_sha256"]):
                raise ValueError(f"FAIL_CLOSED: noncanonical pair ordering at line {line_no}")
            expected = derive_pair(identity)
            if row.get("pair_sha256") != expected or row.get("pair_id") != "cross-repo-pair:" + expected:
                raise ValueError(f"FAIL_CLOSED: pair hash mismatch at line {line_no}")
            if expected in known and known[expected] != identity:
                raise ValueError(f"FAIL_CLOSED: pair key collision/rebinding at line {line_no}")
            known[expected] = identity
    return known


def verify_loop_ledger(path):
    known = {}
    if not path.exists():
        return known
    with path.open("r", encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                raise ValueError(f"FAIL_CLOSED: blank loop ledger line {line_no}")
            row = json.loads(line)
            pairs = row.get("pair_sha256s")
            if not isinstance(pairs, list) or pairs != sorted(pairs):
                raise ValueError(f"FAIL_CLOSED: malformed loop pair set at line {line_no}")
            if any(not isinstance(x, str) or not HEX64.fullmatch(x) for x in pairs):
                raise ValueError(f"FAIL_CLOSED: invalid pair hash in loop at line {line_no}")
            snapshot = row.get("inventory_sha256")
            if not isinstance(snapshot, str) or not HEX64.fullmatch(snapshot):
                raise ValueError(f"FAIL_CLOSED: invalid inventory fingerprint at line {line_no}")
            expected = sha256(LOOP_DOMAIN + bytes.fromhex(snapshot) + b"".join(bytes.fromhex(x) for x in pairs))
            if row.get("loop_sha256") != expected or row.get("loop_id") != "cross-repo-loop:" + expected:
                raise ValueError(f"FAIL_CLOSED: loop key mismatch at line {line_no}")
            if expected in known and known[expected] != (snapshot, pairs):
                raise ValueError(f"FAIL_CLOSED: loop key collision/rebinding at line {line_no}")
            known[expected] = (snapshot, pairs)
    return known


def append_jsonl(path, rows):
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("ab") as stream:
        for row in rows:
            stream.write(canonical(row) + b"\n")
        stream.flush()
        os.fsync(stream.fileno())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--inventory", required=True)
    parser.add_argument("--output-dir", default="audit-output")
    parser.add_argument("--max-pairs", type=int, default=1_000_000)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.max_pairs < 1:
        raise SystemExit("FAIL_CLOSED: --max-pairs must be positive")

    inventory, inventory_hash = read_inventory(args.inventory)
    repos = inventory["repositories"]
    total = sum(len(x["slots"]) for x in repos)
    # Calculate exact cross-repository pair count before any output is opened.
    same_repo_pairs = sum(len(x["slots"]) * (len(x["slots"]) - 1) // 2 for x in repos)
    all_pairs = total * (total - 1) // 2
    expected_pairs = all_pairs - same_repo_pairs
    if expected_pairs > args.max_pairs:
        raise SystemExit(
            f"FAIL_CLOSED: {expected_pairs} cross-repository pairs exceed max {args.max_pairs}; no writes made"
        )

    pair_file = Path(args.output_dir) / "cross_repository_slot_pairs.jsonl"
    loop_file = Path(args.output_dir) / "cross_repository_loop_keys.jsonl"
    existing_pairs = verify_pair_ledger(pair_file)
    existing_loops = verify_loop_ledger(loop_file)

    pending = []
    current_pair_hashes = []
    for i, left_repo in enumerate(repos):
        for right_repo in repos[i + 1:]:
            for left_slot in left_repo["slots"]:
                for right_slot in right_repo["slots"]:
                    identity = pair_identity(
                        left_repo["repository"], left_slot["sha256"],
                        right_repo["repository"], right_slot["sha256"]
                    )
                    pair_hash = derive_pair(identity)
                    current_pair_hashes.append(pair_hash)
                    prior = existing_pairs.get(pair_hash)
                    if prior is not None and prior != identity:
                        raise SystemExit("FAIL_CLOSED: existing pair ledger identity conflict")
                    if prior is None:
                        pending.append({
                            "schema": "NEBULA_CROSS_REPOSITORY_SLOT_PAIR_V1",
                            "pair_id": "cross-repo-pair:" + pair_hash,
                            **identity,
                            "pair_sha256": pair_hash,
                            "inventory_sha256": inventory_hash,
                        })

    current_pair_hashes.sort()
    loop_hash = sha256(
        LOOP_DOMAIN + bytes.fromhex(inventory_hash)
        + b"".join(bytes.fromhex(x) for x in current_pair_hashes)
    )
    loop_record = {
        "schema": "NEBULA_CROSS_REPOSITORY_SLOT_LOOP_V1",
        "loop_id": "cross-repo-loop:" + loop_hash,
        "inventory_sha256": inventory_hash,
        "repository_count": len(repos),
        "slot_count": total,
        "cross_repository_pair_count": len(current_pair_hashes),
        "pair_sha256s": current_pair_hashes,
        "loop_sha256": loop_hash,
    }
    old_loop = existing_loops.get(loop_hash)
    if old_loop is not None and old_loop != (inventory_hash, current_pair_hashes):
        raise SystemExit("FAIL_CLOSED: existing loop ledger identity conflict")
    new_loop = [] if old_loop is not None else [loop_record]

    summary = {
        "repository_count": len(repos),
        "slot_count": total,
        "cross_repository_pair_count": expected_pairs,
        "new_pair_records": len(pending),
        "new_loop_records": len(new_loop),
        "inventory_sha256": inventory_hash,
        "loop_sha256": loop_hash,
        "dry_run": args.dry_run,
    }
    if args.dry_run:
        print(json.dumps(summary, sort_keys=True))
        return
    append_jsonl(pair_file, pending)
    append_jsonl(loop_file, new_loop)
    # Verify persisted outputs after append.
    verify_pair_ledger(pair_file)
    verify_loop_ledger(loop_file)
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        raise SystemExit(2)
