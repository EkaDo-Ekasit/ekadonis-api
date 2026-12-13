# RUN093 — NEBULA Integrated Research System

**State:** Draft review branch · **Master:** NS-TC-000001 · **Engine label:** PULSAR

This package stages an additive, reviewable integration layer for `EkaDo-Ekasit/ekadonis-api`. It does not modify `main`, merge existing pull requests, deploy, or connect external provider accounts.

## Included
- `runtime/nebula_runtime.py`: standard-library local HTTP service; authenticated append-only evidence intake.
- `runtime/test_nebula_runtime.py`: offline unit tests.
- `config/connectors.json`: provider registry with all integrations disabled until independently configured and health-checked.
- `config/research_rooms.json`: six-room research routing map.
- `schemas/evidence-event.schema.json`: evidence event contract.
- `RUN093_PLAN.md`, `RUN093_STATUS.txt`, `NS-TC-000001.tzm`, `index.html`.

## Run locally
```sh
export NEBULA_BRIDGE_TOKEN='replace-with-a-long-random-secret'
python3 runtime/nebula_runtime.py
```
The service binds to loopback only (127.0.0.1:8765). It exposes `GET /health` and authenticated `POST /v1/events`. It does not crawl the web, contact third-party services, or execute biological operations.

Run tests:
```sh
python3 -m unittest discover -s runtime -v
```

## Approval boundaries
- This branch is a proposal; no production deployment or main-branch change.
- Connector entries are `DISABLED` until a separately approved adapter, secret scope and live health check exist.
- No email, calendar, financial, travel, music, booking, payment, or social action is invoked.
- RUN087 is a deterministic synthetic software model only; no wet-lab or biological capability.
- External source material is untrusted input and must be reviewed with provenance.
