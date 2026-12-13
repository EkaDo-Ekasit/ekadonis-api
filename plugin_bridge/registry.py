"""Fail-closed plugin registry.

ChatGPT app availability is not the same as a backend API connection.
A provider is CONNECTED only when a separately installed adapter reports
a successful live health check.
"""
from __future__ import annotations

import os
import re
from datetime import datetime, timezone
from typing import Any, Protocol

from .store import EventStore

_ID = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9._:-]{1,79}$")
_ACTION = re.compile(r"^[a-zA-Z][a-zA-Z0-9._:-]{0,79}$")


class ConnectorAdapter(Protocol):
    def healthcheck(self) -> bool: ...
    def invoke(self, action: str, payload: dict[str, Any], token: str | None) -> dict[str, Any]: ...


class PluginRegistry:
    def __init__(self, store: EventStore) -> None:
        self.store = store
        self.adapters: dict[str, ConnectorAdapter] = {}

    def bind_adapter(self, plugin_id: str, adapter: ConnectorAdapter) -> None:
        if not _ID.fullmatch(plugin_id):
            raise ValueError("invalid plugin_id")
        self.adapters[plugin_id] = adapter

    def register(self, spec: dict[str, Any]) -> dict[str, Any]:
        plugin_id = str(spec.get("plugin_id", "")).strip()
        provider = str(spec.get("provider", "")).strip()
        display_name = str(spec.get("display_name", provider)).strip()
        if not _ID.fullmatch(plugin_id) or not provider or not display_name:
            raise ValueError("plugin_id, provider and display_name are required")
        scopes = spec.get("scopes", [])
        actions = spec.get("allowed_actions", [])
        if not isinstance(scopes, list) or not all(isinstance(x, str) for x in scopes):
            raise ValueError("scopes must be a list of strings")
        if not isinstance(actions, list) or not all(_ACTION.fullmatch(x) for x in actions):
            raise ValueError("allowed_actions must be a list of valid action names")
        auth_env = spec.get("auth_env")
        if auth_env is not None and not re.fullmatch(r"[A-Z][A-Z0-9_]{1,79}", str(auth_env)):
            raise ValueError("auth_env must be an environment variable name, never a token")
        item = {
            "plugin_id": plugin_id, "provider": provider, "display_name": display_name,
            "enabled": bool(spec.get("enabled", True)), "auth_env": auth_env,
            "scopes": scopes, "allowed_actions": actions,
            "status": "UNVERIFIED", "last_checked": None,
        }
        self.store.save_plugin(item)
        self.store.append_event("PLUGIN_REGISTERED", {
            "plugin_id": plugin_id, "provider": provider, "enabled": item["enabled"]
        })
        return item

    def list(self, refresh: bool = False) -> list[dict[str, Any]]:
        items = self.store.get_plugins()
        if refresh:
            return [self.check_status(item["plugin_id"]) for item in items]
        return items

    def get(self, plugin_id: str) -> dict[str, Any] | None:
        return next((x for x in self.store.get_plugins() if x["plugin_id"] == plugin_id), None)

    def check_status(self, plugin_id: str) -> dict[str, Any]:
        item = self.get(plugin_id)
        if item is None:
            raise KeyError(plugin_id)
        now = datetime.now(timezone.utc).isoformat()
        if not item["enabled"]:
            status = "DISABLED"
        elif item["auth_env"] and not os.getenv(item["auth_env"]):
            status = "NEEDS_CREDENTIALS"
        elif plugin_id not in self.adapters:
            status = "ADAPTER_MISSING"
        else:
            try:
                status = "CONNECTED" if self.adapters[plugin_id].healthcheck() is True else "UNAVAILABLE"
            except Exception:
                status = "UNAVAILABLE"
        item["status"] = status
        item["last_checked"] = now
        self.store.save_plugin(item)
        self.store.append_event("PLUGIN_STATUS_CHECKED", {
            "plugin_id": plugin_id, "status": status, "checked_at": now
        })
        return item

    def invoke(self, plugin_id: str, action: str, payload: dict[str, Any]) -> dict[str, Any]:
        item = self.get(plugin_id)
        if item is None or not item["enabled"]:
            raise PermissionError("plugin missing or disabled")
        if action not in item["allowed_actions"]:
            raise PermissionError("action is not allowlisted")
        if item["auth_env"] and not os.getenv(item["auth_env"]):
            raise PermissionError("connector credentials are not configured")
        adapter = self.adapters.get(plugin_id)
        if adapter is None:
            raise RuntimeError("connector adapter is not installed")
        if adapter.healthcheck() is not True:
            raise RuntimeError("connector health check failed; execution blocked")
        token = os.getenv(item["auth_env"]) if item["auth_env"] else None
        result = adapter.invoke(action, payload, token)
        if not isinstance(result, dict):
            raise TypeError("connector adapter must return an object")
        return result
