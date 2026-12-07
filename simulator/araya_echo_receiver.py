#!/usr/bin/env python3
"""Loopback-only ARAYA Echo Room receiver simulator. No external network access."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.681274+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import hashlib, json, threading
from urllib.parse import urlparse

PROTOCOL = "ARAYA-ECHO-ROOM-A"
MAX_BODY = 4096

def validate_event(event: dict) -> dict:
    if not isinstance(event, dict):
        raise ValueError("EVENT_MUST_BE_OBJECT")
    required = ("protocol", "sequence", "event_id", "source", "destination",
                "event_time", "payload", "execution_authorized")
    if any(key not in event for key in required):
        raise ValueError("MISSING_REQUIRED_FIELD")
    if event["protocol"] != PROTOCOL:
        raise ValueError("UNSUPPORTED_PROTOCOL")
    if not isinstance(event["sequence"], int) or event["sequence"] < 1:
        raise ValueError("INVALID_SEQUENCE")
    if not isinstance(event["event_id"], str) or not event["event_id"]:
        raise ValueError("INVALID_EVENT_ID")
    if not isinstance(event["payload"], str) or len(event["payload"].encode()) > MAX_BODY:
        raise ValueError("INVALID_OR_OVERSIZED_PAYLOAD")
    if event["execution_authorized"] is not False:
        raise ValueError("EXECUTION_MUST_REMAIN_DISABLED")
    forbidden = {"code", "script", "shell", "command", "executable"}
    if forbidden.intersection(event):
        raise ValueError("EXECUTABLE_FIELDS_FORBIDDEN")
    return event

def verify_index(index: dict) -> dict:
    if index.get("room_protocol") != PROTOCOL:
        raise ValueError("INVALID_ROOM_PROTOCOL")
    body = index.get("canonical_body")
    digest = index.get("sha256")
    if not isinstance(body, str) or not isinstance(digest, str):
        raise ValueError("MISSING_INTEGRITY_FIELDS")
    actual = hashlib.sha256(body.encode("utf-8")).hexdigest()
    if actual != digest:
        raise ValueError("SHA256_MISMATCH")
    try:
        event = json.loads(body)
    except json.JSONDecodeError as exc:
        raise ValueError("INVALID_CANONICAL_BODY") from exc
    return validate_event(event)

class EchoStore:
    """In-memory append-only store for simulation only."""
    def __init__(self):
        self._events = []
        self._ids = set()
        self._lock = threading.Lock()

    def append(self, event: dict) -> dict:
        safe = validate_event(event)
        with self._lock:
            if safe["event_id"] in self._ids:
                raise ValueError("DUPLICATE_EVENT_ID")
            if self._events and safe["sequence"] <= self._events[-1]["sequence"]:
                raise ValueError("SEQUENCE_MUST_INCREASE")
            self._events.append(dict(safe))
            self._ids.add(safe["event_id"])
            return {"status": "ACCEPTED", "event_id": safe["event_id"],
                    "sequence": safe["sequence"], "execution_authorized": False}

    def snapshot(self):
        with self._lock:
            return [dict(item) for item in self._events]

STORE = EchoStore()

class Handler(BaseHTTPRequestHandler):
    server_version = "ARAYA-Echo-Sim/0.1"

    def _reply(self, status, obj):
        data = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        route = urlparse(self.path).path
        if route == "/health":
            return self._reply(200, {"status": "SIMULATOR_ONLY", "protocol": PROTOCOL})
        if route == "/inbox":
            return self._reply(200, {"events": STORE.snapshot(), "count": len(STORE.snapshot())})
        return self._reply(404, {"error": "NOT_FOUND"})

    def do_POST(self):
        if urlparse(self.path).path != "/echo":
            return self._reply(404, {"error": "NOT_FOUND"})
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length < 1 or length > MAX_BODY:
                raise ValueError("INVALID_CONTENT_LENGTH")
            event = json.loads(self.rfile.read(length))
            ack = STORE.append(event)
            return self._reply(202, ack)
        except (ValueError, json.JSONDecodeError) as exc:
            return self._reply(400, {"error": str(exc)})

    def log_message(self, fmt, *args):
        print("[ARAYA SIM]", fmt % args)

def serve(host="127.0.0.1", port=8765):
    if host not in ("127.0.0.1", "::1", "localhost"):
        raise ValueError("SIMULATOR_MUST_BIND_LOOPBACK_ONLY")
    server = ThreadingHTTPServer((host, port), Handler)
    print(f"ARAYA Echo Receiver SIM only: http://{host}:{port}")
    print("No Bluetooth, Wi-Fi discovery, external network, or device control.")
    server.serve_forever()

if __name__ == "__main__":
    serve()
