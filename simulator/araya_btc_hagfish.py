"""ARAYA BTC Hagfish: bounded, append-only Bitcoin network data intake.

This module processes caller-supplied public metadata/events only. It does not
connect to Bitcoin, hold keys, sign transactions, spend funds, or claim BTC.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.675160+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from hashlib import sha256
import json
from typing import Any, Iterable

ALLOWED_TYPES = {"BLOCK", "TRANSACTION", "UTXO", "MEMPOOL", "MARKET"}
MAX_PROTOCOL_SUPPLY_BTC = 21_000_000
DEFAULT_MAX_EVENTS = 10_000


@dataclass(frozen=True)
class EchoEvent:
    event_id: str
    event_type: str
    source_id: str
    observed_at_utc: str
    payload: dict[str, Any]
    verification_status: str = "UNVERIFIED"
    permission_status: str = "ALLOWED"
    asset_transfer: bool = False
    ownership_claim: bool = False


class BtcHagfish:
    """Append-only event ledger with deduplication and bounded ingestion."""

    def __init__(self, max_events: int = DEFAULT_MAX_EVENTS):
        if max_events < 1:
            raise ValueError("max_events must be positive")
        self.max_events = max_events
        self._events: list[EchoEvent] = []
        self._seen: set[str] = set()

    @staticmethod
    def _timestamp(value: str | None) -> str:
        if value is None:
            return datetime.now(timezone.utc).isoformat()
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            raise ValueError("timestamp must include timezone")
        return parsed.astimezone(timezone.utc).isoformat()

    def ingest(self, record: dict[str, Any]) -> EchoEvent:
        if len(self._events) >= self.max_events:
            raise OverflowError("ingestion limit reached")
        event_id = str(record.get("event_id", "")).strip()
        source_id = str(record.get("source_id", "")).strip()
        event_type = str(record.get("event_type", "")).upper()
        if not event_id or not source_id:
            raise ValueError("event_id and source_id are required")
        if event_type not in ALLOWED_TYPES:
            raise ValueError("unsupported event_type")
        if event_id in self._seen:
            raise ValueError("duplicate event_id")
        if record.get("asset_transfer") or record.get("ownership_claim"):
            raise ValueError("data ingestion cannot represent asset transfer or ownership")
        status = str(record.get("verification_status", "UNVERIFIED")).upper()
        if status not in {"VERIFIED", "UNVERIFIED", "DISPUTED", "UNKNOWN"}:
            raise ValueError("invalid verification_status")
        permission = str(record.get("permission_status", "ALLOWED")).upper()
        if permission != "ALLOWED":
            raise PermissionError("source is not authorized for ingestion")
        payload = record.get("payload", {})
        if not isinstance(payload, dict):
            raise ValueError("payload must be an object")
        event = EchoEvent(
            event_id=event_id,
            event_type=event_type,
            source_id=source_id,
            observed_at_utc=self._timestamp(record.get("observed_at_utc")),
            payload=payload,
            verification_status=status,
            permission_status=permission,
        )
        self._events.append(event)
        self._seen.add(event_id)
        return event

    def ingest_many(self, records: Iterable[dict[str, Any]]) -> list[EchoEvent]:
        added = []
        for record in records:
            added.append(self.ingest(record))
        return added

    def export_jsonl(self) -> str:
        return "".join(json.dumps(asdict(e), sort_keys=True) + "\n" for e in self._events)

    def report(self) -> dict[str, Any]:
        counts = {kind: 0 for kind in sorted(ALLOWED_TYPES)}
        for event in self._events:
            counts[event.event_type] += 1
        body = self.export_jsonl().encode("utf-8")
        return {
            "module": "ARAYA_BTC_HAGFISH",
            "mode": "SIMULATION_ONLY",
            "events_total": len(self._events),
            "events_by_type": counts,
            "ledger_sha256": sha256(body).hexdigest(),
            "asset_transfer": False,
            "btc_ownership_claim": False,
            "max_protocol_supply_btc": MAX_PROTOCOL_SUPPLY_BTC,
            "supply_note": "Protocol ceiling reference; not a claim that all BTC exist, are issued, accessible, or ingested.",
            "external_connection": False,
            "execution_authorized": False,
        }
