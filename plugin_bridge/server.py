"""Minimal standard-library HTTP API for the EKADONIS Plugin Bridge.

Run: python -m plugin_bridge.server
Writes require EKADONIS_BRIDGE_TOKEN. Bind to localhost by default.
"""
from __future__ import annotations

import hmac
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

from .engine import OmniLoop
from .registry import PluginRegistry
from .store import EventStore
from .github_discussions import GitHubDiscussionsAdapter

store = EventStore(os.getenv("EKADONIS_BRIDGE_DB", "ekadonis_plugin_bridge.sqlite3"))
registry = PluginRegistry(store)
engine = OmniLoop(registry, store)

# Read-only GitHub Discussions adapter. It remains unusable until the
# environment token is configured and the plugin is explicitly registered.
registry.bind_adapter("github.discussions", GitHubDiscussionsAdapter())


class Handler(BaseHTTPRequestHandler):
    server_version = "EkadonisPluginBridge/0.1"

    def _send(self, code: int, data: dict) -> None:
        raw = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def _authorized(self) -> bool:
        expected = os.getenv("EKADONIS_BRIDGE_TOKEN")
        supplied = self.headers.get("Authorization", "")
        if not expected:
            return False
        return hmac.compare_digest(supplied, "Bearer " + expected)

    def _body(self) -> dict:
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError as exc:
            raise ValueError("invalid Content-Length") from exc
        if length < 1 or length > 65536:
            raise ValueError("request body must be between 1 and 65536 bytes")
        value = json.loads(self.rfile.read(length).decode("utf-8"))
        if not isinstance(value, dict):
            raise ValueError("JSON body must be an object")
        return value

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/healthz":
            self._send(200, {"ok": True, "service": "ekadonis-plugin-bridge",
                             "cell_id": "NS-TC-000001", "mode": "SIM_ONLY"})
        elif parsed.path == "/plugins":
            self._send(200, {"plugins": registry.list(refresh=parse_qs(parsed.query).get("refresh") == ["1"])})
        elif parsed.path == "/events":
            self._send(200, {"events": store.list_events(parse_qs(parsed.query).get("limit", ["100"])[0])})
        else:
            self._send(404, {"error": "not_found"})

    def do_POST(self) -> None:
        if not self._authorized():
            self._send(401, {"error": "unauthorized", "policy": "FAIL_CLOSED"})
            return
        try:
            body = self._body()
            if self.path == "/plugins/register":
                self._send(201, {"plugin": registry.register(body)})
            elif self.path == "/omni/run":
                self._send(200, engine.run(body))
            else:
                self._send(404, {"error": "not_found"})
        except (ValueError, json.JSONDecodeError) as exc:
            self._send(400, {"error": "bad_request", "message": str(exc)})
        except Exception as exc:
            self._send(500, {"error": type(exc).__name__, "message": str(exc)[:240]})

    def log_message(self, fmt: str, *args: object) -> None:
        # Avoid logging request bodies or credentials.
        super().log_message(fmt, *args)


def main() -> None:
    host = os.getenv("EKADONIS_BRIDGE_HOST", "127.0.0.1")
    port = int(os.getenv("EKADONIS_BRIDGE_PORT", "8787"))
    server = ThreadingHTTPServer((host, port), Handler)
    print(f"EKADONIS Plugin Bridge listening on http://{host}:{port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
