#!/usr/bin/env python3
"""NEBULA append-only SHA-256 Hash Slots.

Run from a repository checkout:
    python NEBULA_HASH_SLOTS/build_slots.py [--root .] [--max-files N] [--dry-run]

Creates audit-output/hash_slots.bin (one immutable 32-byte slot per unique
SHA-256 digest), hash_slots.jsonl (slot manifest), and file_hashes.jsonl
(path-to-digest observations). It never edits source files or commits changes.
Sensitive-looking paths and files over 50 MiB are skipped by default.
Git LFS pointer files are hashed as the exact pointer bytes present locally.
"""
from __future__ import annotations
import argparse, hashlib, json, os, re
from pathlib import Path

WIDTH = 32
MAX_BYTES = 50 * 1024 * 1024
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", ".next",
             "dist", "build", "vendor", "audit-output"}
SECRET_PARTS = re.compile(r"(^|/)(\.env($|\.)|secrets?($|/)|credentials?($|/)|private[_-]?keys?($|/)|id_rsa($|\.)|.*\.pem$|.*\.p12$|.*\.pfx$|.*\.key$)", re.I)

def sha_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def load_slots(binary: Path, manifest: Path):
    slots = {}
    if not manifest.exists():
        if binary.exists() and binary.stat().st_size:
            raise SystemExit("FAIL_CLOSED: binary exists without manifest")
        return slots
    offset = 0
    with manifest.open("r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            row = json.loads(line)
            digest = row.get("sha256", "")
            if not re.fullmatch(r"[0-9a-f]{64}", digest):
                raise SystemExit(f"FAIL_CLOSED: invalid digest at manifest line {line_no}")
            if row.get("offset") != offset or row.get("width") != WIDTH:
                raise SystemExit(f"FAIL_CLOSED: slot layout mismatch at line {line_no}")
            if row.get("slot_id") != "sha256-slot:" + digest or digest in slots:
                raise SystemExit(f"FAIL_CLOSED: slot identity/duplicate mismatch at line {line_no}")
            slots[digest] = offset
            offset += WIDTH
    if not binary.exists() or binary.stat().st_size != offset:
        raise SystemExit("FAIL_CLOSED: binary size does not match manifest")
    with binary.open("rb") as f:
        for digest, pos in slots.items():
            f.seek(pos)
            if f.read(WIDTH).hex() != digest:
                raise SystemExit("FAIL_CLOSED: slot bytes do not match manifest")
    return slots

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--max-files", type=int, default=0, help="0 means no file-count cap")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    root = Path(args.root).resolve()
    out = root / "audit-output"
    binary, manifest, observations = out / "hash_slots.bin", out / "hash_slots.jsonl", out / "file_hashes.jsonl"
    slots = load_slots(binary, manifest)
    known_obs = set()
    if observations.exists():
        with observations.open("r", encoding="utf-8") as f:
            for line in f:
                row = json.loads(line)
                known_obs.add((row["path"], row["sha256"]))
    candidates = []
    skipped = {"sensitive": 0, "large": 0, "symlink": 0, "unreadable": 0}
    for base, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not (Path(base) / d).is_symlink()]
        for name in files:
            p = Path(base) / name
            rel = p.relative_to(root).as_posix()
            if rel.startswith("audit-output/") or SECRET_PARTS.search(rel):
                skipped["sensitive"] += 1; continue
            try:
                if p.is_symlink(): skipped["symlink"] += 1; continue
                if p.stat().st_size > MAX_BYTES: skipped["large"] += 1; continue
                digest = sha_file(p)
                candidates.append((rel, digest))
            except (OSError, PermissionError):
                skipped["unreadable"] += 1
            if args.max_files and len(candidates) >= args.max_files:
                break
        if args.max_files and len(candidates) >= args.max_files:
            break
    new_digests = sorted({d for _, d in candidates if d not in slots})
    new_obs = [(p, d) for p, d in candidates if (p, d) not in known_obs]
    if args.dry_run:
        print(json.dumps({"files_seen": len(candidates), "new_slots": len(new_digests),
                          "new_file_observations": len(new_obs), "skipped": skipped}, sort_keys=True))
        return
    out.mkdir(parents=True, exist_ok=True)
    with binary.open("ab") as bf, manifest.open("a", encoding="utf-8") as mf:
        for digest in new_digests:
            pos = bf.tell()
            if pos % WIDTH:
                raise SystemExit("FAIL_CLOSED: binary is not 32-byte aligned")
            bf.write(bytes.fromhex(digest))
            mf.write(json.dumps({"slot_id": "sha256-slot:" + digest, "sha256": digest,
                                 "offset": pos, "width": WIDTH, "bits": 256},
                                sort_keys=True) + "\n")
            slots[digest] = pos
    with observations.open("a", encoding="utf-8") as of:
        for rel, digest in new_obs:
            of.write(json.dumps({"path": rel, "sha256": digest,
                                 "slot_id": "sha256-slot:" + digest}, sort_keys=True) + "\n")
    print(json.dumps({"files_seen": len(candidates), "unique_slots_total": len(slots),
                      "new_slots": len(new_digests), "new_file_observations": len(new_obs),
                      "skipped": skipped}, sort_keys=True))

if __name__ == "__main__":
    main()
