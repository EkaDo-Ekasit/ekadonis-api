#!/usr/bin/env python3
"""Minimal local-only, authenticated, append-only evidence intake service."""
from __future__ import annotations

import hashlib
import hmac
import json
import os
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

HOST = "127.0.0.1"
PORT = int(os.environ.get("NEBULA_PORT", "8765"))
TOKEN = os.environ.get("NEBULA_BRIDGE_TOKEN", "")
LEDGER = Path(os.environ.get("NEBULA_LEDGER", "var/nebula-events.jsonl"))
MAX_BODY = 64 * 1024
ROOMS = {"R01", "R02", "R03", "R04", "R05", "R06"}


def canonical_bytes(value: dict) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def validate_event(data: object) -> tuple[bool, str]:
    if not isinstance(data, dict):
        return False, "body_must_be_object"
    required = {"event_id", "source_url", "claim", "evidence_class"}
    if not required.issubset(data):
        return False, "missing_required_fields"
    if not all(isinstance(data[k], str) and data[k].strip() for k in required):
        return False, "required_fields_must_be_nonempty_strings"
    if not data["source_url"].startswith("https://"):
        return False, "source_url_must_use_https"
    rooms = data.get("room_ids", [])
    if not isinstance(rooms, list) or any(room not in ROOMS for room in rooms):
        return False, "invalid_room_ids"
    if data["evidence_class"] not in {"PRIMARY_STUDY", "REVIEW", "DATASET", "DOCUMENTATION", "PREPRINT", "USER_NOTE", "UNKNOWN"}:
        return False, "invalid_evidence_class"
    return True, "ok"


def append_event(data: dict) -> dict:
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    previous = "GENESIS"
    if LEDGER.exists():
        with LEDGER.open("rb") as stream:
            for line in stream:
                if line.strip():
                    previous = json.loads(line)["event_hash"]
    event = dict(data)
    event.setdefault("captured_at", datetime.now(timezone.utc).isoformat())
    event.setdefault("status", "UNVERIFIED")
    event["previous_hash"] = previous
    event["event_hash"] = hashlib.sha256(canonical_bytes(event)).hexdigest()
    # O_APPEND prevents replacing prior records; no update/delete API is exposed.
    fd = os.open(str(LEDGER), os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
    try:
        os.write(fd, canonical_bytes(event) + b"\n")
    finally:
        os.close(fd)
    return event


class Handler(BaseHTTPRequestHandler):
    server_version = "NEBULA-RUN093"

    def _send(self, status: int, payload: dict) -> None:
        body = canonical_bytes(payload)
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if urlparse(self.path).path == "/health":
            self._send(200, {"status": "ok", "mode": "local-intake-only", "connectors": "disabled"})
        else:
            self._send(404, {"error": "not_found"})

    def do_POST(self) -> None:
        if urlparse(self.path).path != "/v1/events":
            self._send(404, {"error": "not_found"})
            return
        if not TOKEN:
            self._send(503, {"error": "bridge_token_not_configured"})
            return
        supplied = self.headers.get("Authorization", "")
        if not hmac.compare_digest(supplied, "Bearer " + TOKEN):
            self._send(401, {"error": "unauthorized"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self._send(400, {"error": "invalid_content_length"})
            return
        if length <= 0 or length > MAX_BODY:
            self._send(413, {"error": "body_size_out_of_range"})
            return
        try:
            data = json.loads(self.rfile.read(length))
        except (json.JSONDecodeError, UnicodeDecodeError):
            self._send(400, {"error": "invalid_json"})
            return
        valid, reason = validate_event(data)
        if not valid:
            self._send(422, {"error": reason})
            return
        self._send(201, {"event": append_event(data)})

    def log_message(self, fmt: str, *args: object) -> None:
        # Avoid logging authorization headers or request bodies.
        return


if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit("Set NEBULA_BRIDGE_TOKEN before starting the service.")
    ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
