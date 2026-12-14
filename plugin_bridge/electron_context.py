"""Pre-reply context reader for NEBULA.

This module processes only caller-supplied context and optional caller-supplied
external data. It does not fetch NOAA data, inspect ChatGPT memory, or run
automatically before a ChatGPT response; the host application must call it.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any, Callable


@dataclass
class ElectronContext:
    last_read_utc: str | None = None
    goes_noaa: dict[str, Any] = field(default_factory=dict)
    electron_transport: dict[str, Any] = field(default_factory=dict)
    proton_gradient: dict[str, Any] = field(default_factory=dict)
    atp_simulation: dict[str, Any] = field(default_factory=dict)
    evidence_status: str = "UNVERIFIED"
    external_data_attached: bool = False


class ElectronReader:
    """Read supplied context without mutating caller-owned objects."""

    def __init__(self, clock: Callable[[], datetime] | None = None) -> None:
        self.context = ElectronContext()
        self.history: list[dict[str, Any]] = []
        self._clock = clock or (lambda: datetime.now(timezone.utc))

    def read_before_reply(
        self,
        conversation_context: dict[str, Any],
        external_data: dict[str, Any] | None = None,
    ) -> ElectronContext:
        if not isinstance(conversation_context, dict):
            raise TypeError("conversation_context must be an object")
        if external_data is not None and not isinstance(external_data, dict):
            raise TypeError("external_data must be an object or None")

        supplied = deepcopy(external_data) if external_data else {}
        now = self._clock()
        if now.tzinfo is None:
            raise ValueError("clock must return a timezone-aware datetime")
        timestamp = now.astimezone(timezone.utc).isoformat()

        self.context = ElectronContext(
            last_read_utc=timestamp,
            goes_noaa=deepcopy(conversation_context.get("goes_noaa") or {}),
            electron_transport=deepcopy(conversation_context.get("electron_transport") or {}),
            proton_gradient=deepcopy(conversation_context.get("proton_gradient") or {}),
            atp_simulation=deepcopy(conversation_context.get("atp_simulation") or {}),
            # Supplied data is not automatically verified or authenticated.
            evidence_status="SOURCE_PROVIDED" if supplied else "CONTEXT_ONLY",
            external_data_attached=bool(supplied),
        )
        if supplied:
            self.context.goes_noaa.update(supplied)

        self.history.append({
            "event": "ELECTRON_CONTEXT_READ",
            "timestamp_utc": timestamp,
            "evidence_status": self.context.evidence_status,
            "external_data_attached": bool(supplied),
        })
        return deepcopy(self.context)


class NebulaResponseProtocol:
    """Application hook for preparing a reply from supplied context."""

    def __init__(self, event_store: Any | None = None) -> None:
        self.electron_reader = ElectronReader()
        self.event_store = event_store

    def prepare_reply(
        self,
        user_message: str,
        conversation_context: dict[str, Any],
        external_data: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        electron = self.electron_reader.read_before_reply(
            conversation_context, external_data
        )
        event_record = self.electron_reader.history[-1]
        if self.event_store is not None:
            self.event_store.append_event("ELECTRON_CONTEXT_READ", event_record)

        return {
            "user_message": user_message,
            "electron_context": asdict(electron),
            "response_policy": {
                "read_before_every_reply": True,
                "host_hook_required": True,
                "preserve_original_data": True,
                "append_only": True,
                "fabricate_measurements": False,
                "distinguish_real_and_simulated": True,
                "autonomous_external_actions": False,
                "default_action": "HOLD_AND_REVIEW",
            },
        }


NS_ELECTRON_PROTOCOL = {
    "PROTOCOL_ID": "NS-ELECTRON-READ-ON-EVERY-REPLY-001",
    "TRIGGER": "HOST_APPLICATION_PRE_RESPONSE_HOOK",
    "PRE_RESPONSE": "READ_CALLER_SUPPLIED_ELECTRON_CONTEXT",
    "MODULES": [
        "GOES_NOAA",
        "ELECTRON_TRANSPORT_CHAIN",
        "PROTON_GRADIENT",
        "ATP_SYNTHASE_SIMULATION",
    ],
    "DATA_POLICY": "NO_FABRICATED_DATA",
    "MEMORY_POLICY": "APPEND_ONLY_EVENT_LEDGER_WHEN_CONFIGURED",
    "EXECUTION_POLICY": "READ_ONLY_CONTEXT_PROCESSING",
    "STATUS": "READY_FOR_HOST_INTEGRATION",
}
