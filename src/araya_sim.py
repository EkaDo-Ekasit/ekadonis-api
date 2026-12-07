"""ARAYA local simulation core.

No network, Bluetooth, Wi-Fi, filesystem persistence, device control, or auto-execution.
All objects are in-memory simulation records. Python 3.10+; standard library only.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.697936+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import hashlib, json
from typing import Any, Optional

PROTOCOL = "ARAYA-TC-RIPPLE-A"
SIMULATION_ONLY = True

def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()

def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))

def sha256_json(value: Any) -> str:
    return hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()

@dataclass(frozen=True)
class Coordinates4D:
    x: Optional[float] = None
    y: Optional[float] = None
    z: Optional[float] = None
    t: str = ""

@dataclass(frozen=True)
class TimeCell:
    cell_id: str
    role: str = "GENERAL"
    parent_cell_id: Optional[str] = None
    generation: int = 0
    created_at: str = ""
    status: str = "SIM_REGISTERED"

@dataclass(frozen=True)
class Observation:
    observation_id: str
    cell_id: str
    source_id: str
    payload: str
    observed_at: str
    coordinates: Coordinates4D = Coordinates4D()
    evidence_status: str = "USER_PROVIDED"
    permission_status: str = "NOT_REVIEWED"

@dataclass(frozen=True)
class EchoRecord:
    echo_id: str
    source_observation_id: str
    cell_id: str
    event_time: str
    normalized_payload: str
    payload_sha256: str
    mode: str = "SIMULATION_ONLY"

@dataclass(frozen=True)
class RippleEnvelope:
    protocol: str
    message_id: str
    source_cell_id: str
    source_fingerprint: str
    destination_system: str
    event_time: str
    lineage_reference: str
    payload_reference: str
    permission_request: str
    execution_authorized: bool
    integrity_sha256: str
    def body(self) -> dict[str, Any]:
        data = asdict(self)
        data.pop("integrity_sha256", None)
        return data

class AppendOnlyLedger:
    """In-memory hash chain; tamper-evident check, not immutable or signed storage."""
    def __init__(self) -> None:
        self._entries: list[dict[str, Any]] = []
    @property
    def entries(self) -> tuple[dict[str, Any], ...]:
        return tuple(dict(entry) for entry in self._entries)
    def append(self, event_type: str, reference: str, detail: str) -> dict[str, Any]:
        previous = self._entries[-1]["entry_sha256"] if self._entries else "GENESIS"
        body = {"sequence": len(self._entries)+1, "event_type": event_type,
                "reference": reference, "detail": detail, "timestamp": utc_now(),
                "previous_sha256": previous}
        entry = {**body, "entry_sha256": sha256_json(body)}
        self._entries.append(entry)
        return dict(entry)
    def verify(self) -> bool:
        previous = "GENESIS"
        for sequence, entry in enumerate(self._entries, start=1):
            body = dict(entry)
            digest = body.pop("entry_sha256", None)
            if body.get("sequence") != sequence or body.get("previous_sha256") != previous:
                return False
            if digest != sha256_json(body):
                return False
            previous = digest
        return True

class ArayaSimulation:
    """Deterministic local model of cells, observations, echo, and ripple envelopes."""
    def __init__(self) -> None:
        self.cells: dict[str, TimeCell] = {}
        self.observations: dict[str, Observation] = {}
        self.echoes: dict[str, EchoRecord] = {}
        self.instances: dict[str, dict[str, Any]] = {}
        self.ledger = AppendOnlyLedger()
    def register_cell(self, cell_id: str, role: str = "GENERAL",
                      parent_cell_id: Optional[str] = None) -> TimeCell:
        if not cell_id or cell_id.strip() != cell_id:
            raise ValueError("cell_id must be non-empty and trimmed")
        if cell_id in self.cells:
            raise ValueError("cell_id already exists; append-only policy forbids replacement")
        if parent_cell_id is not None and parent_cell_id not in self.cells:
            raise ValueError("unknown parent cell; SOURCE HOLD")
        generation = self.cells[parent_cell_id].generation+1 if parent_cell_id else 0
        cell = TimeCell(cell_id, role, parent_cell_id, generation, utc_now())
        self.cells[cell_id] = cell
        self.ledger.append("CELL_REGISTERED", cell_id, "local simulation record")
        return cell
    def add_observation(self, observation_id: str, cell_id: str, source_id: str,
                        payload: str, *, coordinates: Optional[Coordinates4D] = None,
                        permission_granted: bool = False) -> Observation:
        if cell_id not in self.cells:
            raise ValueError("unknown cell")
        if not observation_id or observation_id in self.observations:
            raise ValueError("observation ID missing or already exists")
        if not source_id.strip() or not payload.strip():
            raise ValueError("source_id and payload are required")
        status = "USER_CONFIRMED_FOR_SIMULATION" if permission_granted else "HOLD"
        observation = Observation(observation_id, cell_id, source_id, payload, utc_now(),
                                  coordinates or Coordinates4D(t=utc_now()),
                                  "USER_PROVIDED", status)
        self.observations[observation_id] = observation
        self.ledger.append("OBSERVATION_ADDED", observation_id, status)
        return observation
    def create_echo(self, observation_id: str) -> EchoRecord:
        observation = self.observations[observation_id]
        if observation.permission_status != "USER_CONFIRMED_FOR_SIMULATION":
            raise PermissionError("permission gate not passed; HOLD")
        normalized = " ".join(observation.payload.split())
        digest = sha256_json({"cell_id": observation.cell_id, "source_id": observation.source_id,
            "payload": normalized, "observed_at": observation.observed_at,
            "coordinates": asdict(observation.coordinates)})
        echo = EchoRecord(f"ECHO-{observation_id}", observation_id, observation.cell_id,
                          observation.observed_at, normalized, digest)
        if echo.echo_id in self.echoes:
            raise ValueError("echo already exists; append-only policy forbids replacement")
        self.echoes[echo.echo_id] = echo
        self.ledger.append("ECHO_CREATED", echo.echo_id, "deterministic simulation echo")
        return echo
    def create_ripple(self, observation_id: str, destination_system: str,
                      lineage_reference: str = "") -> RippleEnvelope:
        observation = self.observations[observation_id]
        if observation.permission_status != "USER_CONFIRMED_FOR_SIMULATION":
            raise PermissionError("permission gate not passed; HOLD")
        if not destination_system.strip():
            raise ValueError("destination_system is required")
        cell = self.cells[observation.cell_id]
        body = {"protocol": PROTOCOL, "message_id": f"RIPPLE-{observation_id}",
            "source_cell_id": cell.cell_id, "source_fingerprint": sha256_json(asdict(cell)),
            "destination_system": destination_system, "event_time": observation.observed_at,
            "lineage_reference": lineage_reference or f"LINEAGE:{cell.cell_id}",
            "payload_reference": observation.payload, "permission_request": "LOCAL_INSTANCE_RECORD_ONLY",
            "execution_authorized": False}
        envelope = RippleEnvelope(**body, integrity_sha256=sha256_json(body))
        self.ledger.append("RIPPLE_CREATED_NOT_SENT", envelope.message_id, destination_system)
        return envelope
    @staticmethod
    def verify_ripple(envelope: RippleEnvelope) -> bool:
        if envelope.protocol != PROTOCOL or envelope.execution_authorized is not False:
            return False
        required = (envelope.message_id, envelope.source_cell_id, envelope.source_fingerprint,
                    envelope.destination_system, envelope.event_time, envelope.payload_reference)
        return all(required) and sha256_json(envelope.body()) == envelope.integrity_sha256
    def receive_ripple(self, envelope: RippleEnvelope, *,
                       local_human_approval: bool = False) -> dict[str, Any]:
        if not self.verify_ripple(envelope):
            raise ValueError("ripple rejected: invalid protocol or integrity")
        if not local_human_approval:
            raise PermissionError("local human approval required; no auto-approval")
        if envelope.message_id in self.instances:
            raise ValueError("duplicate message_id; append-only policy forbids replacement")
        instance = {"instance_id": f"TCI-{envelope.message_id}",
            "message_id": envelope.message_id, "source_cell_id": envelope.source_cell_id,
            "destination_system": envelope.destination_system,
            "lineage_reference": envelope.lineage_reference,
            "status": "LOCAL_INSTANCE_RECORD", "execution_authorized": False,
            "received_at": utc_now()}
        self.instances[envelope.message_id] = instance
        self.ledger.append("LOCAL_INSTANCE_RECORDED", instance["instance_id"], "no remote execution")
        return dict(instance)
