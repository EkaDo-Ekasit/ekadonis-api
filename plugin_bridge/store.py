"""Append-only SQLite event ledger for NS-TC-000001.

This is an application event log, not a blockchain or a physical time system.
"""
from __future__ import annotations

import hashlib
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class EventStore:
    def __init__(self, database: str = "ekadonis_plugin_bridge.sqlite3") -> None:
        self.database = str(database)
        Path(self.database).parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.database, timeout=10)
        connection.row_factory = sqlite3.Row
        return connection

    def _init_db(self) -> None:
        with self._connect() as db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS bridge_events (
                    seq INTEGER PRIMARY KEY AUTOINCREMENT,
                    event_id TEXT NOT NULL UNIQUE,
                    occurred_at TEXT NOT NULL,
                    cell_id TEXT NOT NULL,
                    event_type TEXT NOT NULL,
                    payload_json TEXT NOT NULL,
                    previous_hash TEXT NOT NULL,
                    event_hash TEXT NOT NULL UNIQUE
                )
            """)
            db.execute("""
                CREATE TABLE IF NOT EXISTS plugin_registry (
                    plugin_id TEXT PRIMARY KEY,
                    provider TEXT NOT NULL,
                    display_name TEXT NOT NULL,
                    enabled INTEGER NOT NULL DEFAULT 1,
                    auth_env TEXT,
                    scopes_json TEXT NOT NULL,
                    actions_json TEXT NOT NULL,
                    status TEXT NOT NULL DEFAULT 'UNVERIFIED',
                    last_checked TEXT
                )
            """)
            # Append-only guarantees apply to the event ledger.
            db.execute("""
                CREATE TRIGGER IF NOT EXISTS bridge_events_no_update
                BEFORE UPDATE ON bridge_events BEGIN
                    SELECT RAISE(ABORT, 'bridge_events is append-only');
                END
            """)
            db.execute("""
                CREATE TRIGGER IF NOT EXISTS bridge_events_no_delete
                BEFORE DELETE ON bridge_events BEGIN
                    SELECT RAISE(ABORT, 'bridge_events is append-only');
                END
            """)

    def append_event(self, event_type: str, payload: dict[str, Any],
                     cell_id: str = "NS-TC-000001") -> dict[str, Any]:
        if not event_type or not isinstance(payload, dict):
            raise ValueError("event_type and object payload are required")
        with self._connect() as db:
            previous = db.execute(
                "SELECT event_hash FROM bridge_events ORDER BY seq DESC LIMIT 1"
            ).fetchone()
            previous_hash = previous["event_hash"] if previous else "GENESIS"
            occurred_at = utc_now()
            seq = db.execute("SELECT COALESCE(MAX(seq), 0) + 1 AS n FROM bridge_events").fetchone()["n"]
            event_id = f"{cell_id}:{seq:012d}"
            canonical = json.dumps(
                {"event_id": event_id, "occurred_at": occurred_at,
                 "cell_id": cell_id, "event_type": event_type,
                 "payload": payload, "previous_hash": previous_hash},
                sort_keys=True, separators=(",", ":"), ensure_ascii=False,
            )
            event_hash = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
            db.execute("""
                INSERT INTO bridge_events
                (event_id, occurred_at, cell_id, event_type, payload_json, previous_hash, event_hash)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (event_id, occurred_at, cell_id, event_type,
                  json.dumps(payload, ensure_ascii=False, sort_keys=True),
                  previous_hash, event_hash))
            return {"seq": seq, "event_id": event_id, "occurred_at": occurred_at,
                    "cell_id": cell_id, "event_type": event_type,
                    "payload": payload, "previous_hash": previous_hash,
                    "event_hash": event_hash}

    def list_events(self, limit: int = 100) -> list[dict[str, Any]]:
        limit = max(1, min(int(limit), 500))
        with self._connect() as db:
            rows = db.execute(
                "SELECT * FROM bridge_events ORDER BY seq DESC LIMIT ?", (limit,)
            ).fetchall()
        result = []
        for row in reversed(rows):
            item = dict(row)
            item["payload"] = json.loads(item.pop("payload_json"))
            result.append(item)
        return result

    def save_plugin(self, item: dict[str, Any]) -> None:
        with self._connect() as db:
            db.execute("""
                INSERT INTO plugin_registry
                (plugin_id, provider, display_name, enabled, auth_env, scopes_json, actions_json, status, last_checked)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(plugin_id) DO UPDATE SET
                    provider=excluded.provider, display_name=excluded.display_name,
                    enabled=excluded.enabled, auth_env=excluded.auth_env,
                    scopes_json=excluded.scopes_json, actions_json=excluded.actions_json,
                    status=excluded.status, last_checked=excluded.last_checked
            """, (item["plugin_id"], item["provider"], item["display_name"],
                  int(item["enabled"]), item.get("auth_env"),
                  json.dumps(item.get("scopes", [])),
                  json.dumps(item.get("allowed_actions", [])),
                  item.get("status", "UNVERIFIED"), item.get("last_checked")))

    def get_plugins(self) -> list[dict[str, Any]]:
        with self._connect() as db:
            rows = db.execute("SELECT * FROM plugin_registry ORDER BY display_name").fetchall()
        return [{
            "plugin_id": r["plugin_id"], "provider": r["provider"],
            "display_name": r["display_name"], "enabled": bool(r["enabled"]),
            "auth_env": r["auth_env"], "scopes": json.loads(r["scopes_json"]),
            "allowed_actions": json.loads(r["actions_json"]),
            "status": r["status"], "last_checked": r["last_checked"],
        } for r in rows]
