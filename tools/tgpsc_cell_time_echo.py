"""Reference lossless TGPSC capsule codec; standard library only."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.715528+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations
import base64
import gzip
import hashlib
import re
from typing import Iterable

PREFIX = "TGPSC1"
CHUNK_SIZE = 1800
LINE_RE = re.compile(r"^TGPSC1\|([^|]+)\|(\d+)/(\d+)\|([0-9a-f]{64})\|([A-Za-z0-9_-]+)$")


def encode_capsule(text: str, chunk_size: int = CHUNK_SIZE) -> list[str]:
    if chunk_size < 1:
        raise ValueError("chunk_size must be positive")
    raw = text.encode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()
    payload = base64.urlsafe_b64encode(gzip.compress(raw, mtime=0)).decode("ascii").rstrip("=")
    chunks = [payload[i:i + chunk_size] for i in range(0, len(payload), chunk_size)] or [""]
    capsule_id = digest[:12]
    total = len(chunks)
    return [f"{PREFIX}|{capsule_id}|{i + 1}/{total}|{digest}|{part}"
            for i, part in enumerate(chunks)]


def decode_capsule(lines: Iterable[str]) -> str:
    parsed = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        match = LINE_RE.fullmatch(line)
        if not match:
            raise ValueError("CAPSULE_FORMAT_INVALID")
        capsule_id, index, total, digest, payload = match.groups()
        parsed.append((capsule_id, int(index), int(total), digest, payload))
    if not parsed:
        raise ValueError("EMPTY_CAPSULE")
    capsule_id, _, total, digest, _ = parsed[0]
    if any(row[0] != capsule_id or row[2] != total or row[3] != digest
           for row in parsed):
        raise ValueError("MIXED_CAPSULES")
    parts = {}
    for _, index, _, _, payload in parsed:
        if index < 1 or index > total:
            raise ValueError("CHUNK_INDEX_INVALID")
        if index in parts:
            raise ValueError("DUPLICATE_CHUNK_HOLD")
        parts[index] = payload
    if len(parts) != total:
        raise ValueError("MISSING_CHUNK_HOLD")
    encoded = "".join(parts[i] for i in range(1, total + 1))
    padded = encoded + "=" * ((4 - len(encoded) % 4) % 4)
    try:
        raw = gzip.decompress(base64.urlsafe_b64decode(padded.encode("ascii")))
    except Exception as exc:
        raise ValueError("CORRUPTED_DATA_HOLD") from exc
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError("CHECKSUM_MISMATCH_HOLD")
    try:
        return raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise ValueError("UTF8_INVALID_HOLD") from exc
