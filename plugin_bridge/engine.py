"""OMNI-LOOP orchestration for NS-TC-000001."""
from __future__ import annotations

from typing import Any

from .registry import PluginRegistry
from .store import EventStore


class OmniLoop:
    STAGES = ("IMPULSE", "BUFFER", "WISDOM", "ACTION", "LEARNING")

    def __init__(self, registry: PluginRegistry, store: EventStore) -> None:
        self.registry = registry
        self.store = store

    def run(self, request: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(request, dict):
            raise ValueError("request must be an object")
        plugin_id = request.get("plugin_id")
        action = request.get("action")
        payload = request.get("payload", {})
        if not isinstance(plugin_id, str) or not isinstance(action, str) or not isinstance(payload, dict):
            raise ValueError("plugin_id, action and object payload are required")

        trace = []
        for stage in self.STAGES[:3]:
            self.store.append_event("OMNI_STAGE", {"stage": stage, "plugin_id": plugin_id})
            trace.append(stage)

        try:
            result = self.registry.invoke(plugin_id, action, payload)
            self.store.append_event("OMNI_ACTION_SUCCEEDED", {
                "plugin_id": plugin_id, "action": action, "result_keys": sorted(result.keys())
            })
            trace.append("ACTION")
            self.store.append_event("OMNI_STAGE", {
                "stage": "LEARNING", "outcome": "OBSERVED", "plugin_id": plugin_id
            })
            trace.append("LEARNING")
            return {"ok": True, "cell_id": "NS-TC-000001", "mode": "SIM_ONLY",
                    "trace": trace, "result": result}
        except Exception as exc:
            self.store.append_event("OMNI_ACTION_BLOCKED", {
                "plugin_id": plugin_id, "action": action,
                "reason": type(exc).__name__, "message": str(exc)[:240]
            })
            return {"ok": False, "cell_id": "NS-TC-000001",
                    "mode": "FAIL_CLOSED", "trace": trace,
                    "error": type(exc).__name__, "message": str(exc)[:240]}
