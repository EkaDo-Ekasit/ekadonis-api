"""NEBULA N-001 chromosome-level event lineage simulator.

Simulation only: no hardware, network, storage service, or external connector calls.
"""
from dataclasses import dataclass, asdict
from enum import Enum
from typing import Optional, List, Dict, Any


class EventType(str, Enum):
    MOVE = "MOVE"
    REFLECT = "REFLECT"
    TRANSMIT = "TRANSMIT"
    EXCHANGE = "EXCHANGE"
    ACK = "ACK"
    REJECT = "REJECT"
    RECOVER = "RECOVER"
    HOLD = "HOLD"
    RECONCILE = "RECONCILE"


class Status(str, Enum):
    CAPTURED = "CAPTURED"
    VALIDATED = "VALIDATED"
    ROUTED = "ROUTED"
    SENT = "SENT"
    RECEIVED = "RECEIVED"
    ACKNOWLEDGED = "ACKNOWLEDGED"
    EXCHANGED = "EXCHANGED"
    RECONCILED = "RECONCILED"
    ARCHIVED = "ARCHIVED"
    HOLD = "HOLD"
    REJECTED = "REJECTED"
    FAILED = "FAILED"


@dataclass(frozen=True)
class Event:
    event_id: str
    sequence: int
    logical_time: int
    event_type: str
    source_id: str
    destination_id: str
    parent_event_id: Optional[str]
    correlation_id: str
    payload_ref: str
    state_before: str
    state_after: str
    permission_status: str
    validation_status: str
    result_status: str
    provenance: str
    note: str = ""


class EventLedger:
    """Append-only in-memory ledger; IDs and clock are simulation inputs."""
    def __init__(self):
        self.events: List[Event] = []
        self._sequence = 0
        self._logical_time = 0

    def append(self, *, event_id: str, event_type: EventType, source: str,
               destination: str, correlation_id: str, payload_ref: str,
               state_before: Status, state_after: Status,
               permission: str = "UNKNOWN", validation: str = "UNKNOWN",
               result: Status = Status.HOLD, parent: Optional[str] = None,
               provenance: str = "USER_PROVIDED_NOT_VERIFIED",
               note: str = "") -> Event:
        self._sequence += 1
        self._logical_time += 1
        event = Event(
            event_id=event_id, sequence=self._sequence,
            logical_time=self._logical_time, event_type=event_type.value,
            source_id=source, destination_id=destination,
            parent_event_id=parent, correlation_id=correlation_id,
            payload_ref=payload_ref, state_before=state_before.value,
            state_after=state_after.value, permission_status=permission,
            validation_status=validation, result_status=result.value,
            provenance=provenance, note=note)
        self.events.append(event)
        return event

    def transmit(self, event_id: str, source: str, destination: str,
                 correlation_id: str, payload_ref: str,
                 permission: str, validated: bool) -> Event:
        if permission != "AUTHORIZED" or not validated:
            return self.append(
                event_id=event_id, event_type=EventType.HOLD, source=source,
                destination=destination, correlation_id=correlation_id,
                payload_ref=payload_ref, state_before=Status.CAPTURED,
                state_after=Status.HOLD, permission=permission,
                validation="FAILED_OR_UNKNOWN", result=Status.HOLD,
                note="Transmission blocked; source record preserved.")
        return self.append(
            event_id=event_id, event_type=EventType.TRANSMIT, source=source,
            destination=destination, correlation_id=correlation_id,
            payload_ref=payload_ref, state_before=Status.ROUTED,
            state_after=Status.SENT, permission=permission,
            validation="PASS", result=Status.SENT,
            note="SENT does not imply RECEIVED or ACKNOWLEDGED.")

    def reflect(self, event_id: str, parent: Event, responder: str,
                payload_ref: str) -> Event:
        return self.append(
            event_id=event_id, event_type=EventType.REFLECT,
            source=responder, destination=parent.source_id,
            correlation_id=parent.correlation_id, payload_ref=payload_ref,
            state_before=Status.RECEIVED, state_after=Status.RECEIVED,
            permission="AUTHORIZED", validation="PASS",
            result=Status.RECEIVED, parent=parent.event_id,
            note="Reflection is a new event; parent is immutable.")

    def exchange(self, outbound_id: str, inbound_id: str, left: str,
                 right: str, correlation_id: str, outbound_ref: str,
                 inbound_ref: str, permission: str, validated: bool):
        outbound = self.transmit(outbound_id, left, right, correlation_id,
                                 outbound_ref, permission, validated)
        inbound = self.append(
            event_id=inbound_id, event_type=EventType.EXCHANGE,
            source=right, destination=left, correlation_id=correlation_id,
            payload_ref=inbound_ref, state_before=Status.RECEIVED,
            state_after=Status.EXCHANGED, permission=permission,
            validation="PASS" if validated else "FAILED_OR_UNKNOWN",
            result=Status.EXCHANGED if permission == "AUTHORIZED" and validated
                   else Status.HOLD,
            parent=outbound.event_id,
            note="Inbound leg is separately recorded; no implied success.")
        return outbound, inbound

    def acknowledge(self, event_id: str, sent_event: Event,
                    receiver: str, explicit_receipt: bool) -> Event:
        ok = explicit_receipt and sent_event.result_status == Status.SENT.value
        return self.append(
            event_id=event_id, event_type=EventType.ACK,
            source=receiver, destination=sent_event.source_id,
            correlation_id=sent_event.correlation_id,
            payload_ref="receipt:" + sent_event.event_id,
            state_before=Status.RECEIVED if ok else Status.HOLD,
            state_after=Status.ACKNOWLEDGED if ok else Status.HOLD,
            permission="AUTHORIZED" if ok else "UNKNOWN",
            validation="PASS" if ok else "NO_EXPLICIT_RECEIPT",
            result=Status.ACKNOWLEDGED if ok else Status.HOLD,
            parent=sent_event.event_id)

    def export_records(self) -> List[Dict[str, Any]]:
        return [asdict(event) for event in self.events]


def demo() -> List[Dict[str, Any]]:
    ledger = EventLedger()
    sent = ledger.transmit(
        "EV-0001", "RING_WATCH", "BLACK_BOX", "CORR-001",
        "payload:signal-001", "AUTHORIZED", True)
    ledger.acknowledge("EV-0002", sent, "BLACK_BOX", True)
    ledger.reflect("EV-0003", sent, "BLACK_BOX", "payload:reflection-001")
    ledger.exchange("EV-0004", "EV-0005", "BLACK_BOX", "HEADSET",
                    "CORR-002", "payload:direction-command",
                    "payload:status-return", "AUTHORIZED", True)
    return ledger.export_records()


if __name__ == "__main__":
    for row in demo():
        print(row)
