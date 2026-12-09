"""Fail-closed registry for EKADONIS Universal Workspace connectors."""
from __future__ import annotations
from dataclasses import dataclass, asdict
from enum import Enum
from typing import Callable, Optional

class Status(str, Enum):
    NOT_CONNECTED = "not_connected"
    CONFIGURED = "configured"
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    DISABLED = "disabled"

@dataclass(frozen=True)
class Connector:
    id: str
    domain: str
    auth: str
    status: Status = Status.NOT_CONNECTED
    enabled: bool = False
    healthcheck: Optional[Callable[[], bool]] = None

    def public_state(self) -> dict:
        row = asdict(self)
        row.pop("healthcheck", None)
        row["status"] = self.status.value
        return row

class ConnectorRegistry:
    def __init__(self) -> None:
        self._items: dict[str, Connector] = {}

    def register(self, connector: Connector) -> None:
        if connector.id in self._items:
            raise ValueError(f"connector already registered: {connector.id}")
        self._items[connector.id] = connector

    def healthcheck(self, connector_id: str) -> Connector:
        current = self._items[connector_id]
        if not current.enabled or current.healthcheck is None:
            updated = Connector(**{**current.__dict__, "status": Status.NOT_CONNECTED})
        else:
            try:
                ok = bool(current.healthcheck())
            except Exception:
                ok = False
            updated = Connector(**{
                **current.__dict__,
                "status": Status.HEALTHY if ok else Status.DEGRADED,
            })
        self._items[connector_id] = updated
        return updated

    def require_healthy(self, connector_id: str) -> Connector:
        item = self._items[connector_id]
        if item.status is not Status.HEALTHY:
            raise PermissionError(f"connector is not healthy: {connector_id}")
        return item

    def snapshot(self) -> list[dict]:
        return [self._items[k].public_state() for k in sorted(self._items)]
