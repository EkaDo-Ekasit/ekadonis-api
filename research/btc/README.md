# NEBULA BTC HAGFISH — research module

Status: REFERENCE_ONLY
Mode: SIMULATION_ONLY
Version: NO_VERSION
Rule: ADD_MORE_NEVER_ERASE

- [System specification](NEBULA_BTC_HAGFISH_001.md)
- [Machine-readable manifest](NEBULA_BTC_HAGFISH_001.json)
- [Public source register](BTC_PUBLIC_SOURCE_REGISTER.json)
- [Timestamped market observation](BTC_MARKET_OBSERVATION_2026-12-09.json)
- [Synthetic test fixtures](BTC_SYNTHETIC_TEST_FIXTURES.json)
- [Room routing metadata](NEBULA_BTC_ROOM_ROUTING.json)

The module separates Bitcoin network data, BTC asset/market observations, and NEBULA's internal event model. It does not custody assets, access wallets, create/sign/broadcast transactions, trade, or activate external services.

Validation:
`python -m unittest tests.test_btc_hagfish -v`
`python scripts/validate_btc_hagfish.py`

A passing validator proves only the local record contract and synthetic fixtures. It does not validate a live Bitcoin node, chain consensus, Lightning node, exchange account, financial position, or production integration.
